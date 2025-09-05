#!/usr/bin/env python3
"""
Adaptive Testing Demo with LinUCB
- Single-session demo mode (one subject)
- Batch mode: run multiple sessions across subjects
"""
from linucb import LinUCB, LinUCBConfig
import os, random, datetime, argparse
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import numpy as np

# ----- Grid setup for theta -----
THETA_MIN, THETA_MAX, THETA_STEP = -3.0, 3.0, 0.01
THETA_GRID = np.arange(THETA_MIN, THETA_MAX + THETA_STEP, THETA_STEP)
EPS = 1e-12

def gaussian_pdf(x, mu, sigma):
    coef = 1.0 / (np.sqrt(2*np.pi) * max(sigma, 1e-6))
    return coef * np.exp(-0.5 * ((x - mu) / max(sigma, 1e-6))**2)

def logistic(x):
    # numerically stable sigmoid
    return 1.0 / (1.0 + np.exp(-np.clip(x, -40, 40)))

def prior_from_student(student):
    # prior over grid from current mean (ability_est) and std (sem)
    p = gaussian_pdf(THETA_GRID, student.ability_est, max(student.sem, 1e-3))
    p = p / (p.sum() + EPS)
    return p

def likelihood_2pl(theta_grid, a, b, correct):
    p_correct = logistic(a * (theta_grid - b))
    return p_correct if correct else (1.0 - p_correct)

def posterior_update(prior, likelihood):
    unnorm = prior * likelihood
    z = unnorm.sum() + EPS
    post = unnorm / z
    return post

def dist_mean_std(theta_grid, p):
    m = (theta_grid * p).sum()
    v = ((theta_grid - m)**2 * p).sum()
    return m, np.sqrt(max(v, 1e-12))

def entropy(p):
    # natural logs; reward will be in nats
    p_safe = np.clip(p, EPS, 1.0)
    return -np.sum(p_safe * np.log(p_safe))

def kl_divergence(p_post, p_prior):
    p = np.clip(p_post, EPS, 1.0)
    q = np.clip(p_prior, EPS, 1.0)
    return np.sum(p * (np.log(p) - np.log(q)))

# ---------------- CONFIG ----------------
ITEMS_PATH = "data/items.csv"
LOG_DIR = "logs/sessions"
ID_COL = "No_Butir_Soal"
FEATURE_COLS = ["difficulty", "discrimination"]

# ----- Grid setup for theta -----
THETA_MIN, THETA_MAX, THETA_STEP = -3.0, 3.0, 0.01
THETA_GRID = np.arange(THETA_MIN, THETA_MAX + THETA_STEP, THETA_STEP)
EPS = 1e-12

def gaussian_pdf(x, mu, sigma):
    coef = 1.0 / (np.sqrt(2*np.pi) * max(sigma, 1e-6))
    return coef * np.exp(-0.5 * ((x - mu) / max(sigma, 1e-6))**2)

def logistic(x):
    # numerically stable sigmoid
    return 1.0 / (1.0 + np.exp(-np.clip(x, -40, 40)))

def prior_from_student(student):
    # prior over grid from current mean (ability_est) and std (sem)
    p = gaussian_pdf(THETA_GRID, student.ability_est, max(student.sem, 1e-3))
    p = p / (p.sum() + EPS)
    return p

def likelihood_2pl(theta_grid, a, b, correct):
    p_correct = logistic(a * (theta_grid - b))
    return p_correct if correct else (1.0 - p_correct)

def posterior_update(prior, likelihood):
    unnorm = prior * likelihood
    z = unnorm.sum() + EPS
    post = unnorm / z
    return post

def dist_mean_std(theta_grid, p):
    m = (theta_grid * p).sum()
    v = ((theta_grid - m)**2 * p).sum()
    return m, np.sqrt(max(v, 1e-12))

def entropy(p):
    # natural logs; reward will be in nats
    p_safe = np.clip(p, EPS, 1.0)
    return -np.sum(p_safe * np.log(p_safe))

def kl_divergence(p_post, p_prior):
    p = np.clip(p_post, EPS, 1.0)
    q = np.clip(p_prior, EPS, 1.0)
    return np.sum(p * (np.log(p) - np.log(q)))

ALPHA = 0.3
MAX_ITEMS = 20
SEM_THRESHOLD = 0.30
RANDOM_SEED = 42
REWARD_MODE = "kl"       # choose: "kl" or "entropy"

# ---------------- STUDENT MODEL ----------------
class Student:
    def __init__(self, ability_est=0.0, sem=1.0):
        self.ability_est = ability_est
        self.sem = sem
        self.history = []
        self.last_posterior = None  # optional: for debugging

    def bayes_update(self, item, correct, posterior):
        # Set to posterior mean/std
        m, s = dist_mean_std(THETA_GRID, posterior)
        self.ability_est = float(m)
        self.sem = float(s)
        self.last_posterior = posterior
        self.history.append({"item": item["No_Butir_Soal"], "correct": bool(correct)})

    # keep the signature compatible with your loop; you won't use this anymore:
    def update(self, item, correct):
        pass

# ---------------- CONTEXT ----------------
def build_context(student, item):
    item_feats = item[FEATURE_COLS].values.astype(float)
    student_feats = np.array([student.ability_est, student.sem])
    return np.concatenate([student_feats, item_feats])

def compute_reward(student, item, correct):
    """
    True information-theoretic reward:
    - Build prior from student's (mu, sigma)
    - Update with item likelihood and response
    - Return KL(post || prior) or entropy reduction
    """
    a = float(item["discrimination"])
    b = float(item["difficulty"])

    prior = prior_from_student(student)
    like = likelihood_2pl(THETA_GRID, a, b, correct)
    post = posterior_update(prior, like)

    if REWARD_MODE == "kl":
        reward = kl_divergence(post, prior)
    elif REWARD_MODE == "entropy":
        reward = entropy(prior) - entropy(post)
    else:
        reward = kl_divergence(post, prior)  # default

    return float(reward), post


# ---------------- RUN ONE SESSION ----------------
def run_session(items, subject, seed, save_log=True, verbose=True):
    np.random.seed(seed)
    arms = items[ID_COL].tolist()

    # init LinUCB (disjoint, per-arm)
    cfg = LinUCBConfig(alpha=ALPHA, d=len(FEATURE_COLS), arms=arms)
    bandit = LinUCB(cfg)

    student = Student()
    log_rows = []

    for t in range(MAX_ITEMS):
        # Build contexts for all candidate arms
        contexts = {arm: items[FEATURE_COLS].iloc[i].values.astype(float)
                    for i, arm in enumerate(arms)}

        # Select arm
        chosen_arm, scores = bandit.select(contexts)
        chosen_idx = items.index[items[ID_COL] == chosen_arm][0]
        chosen_item = items.iloc[chosen_idx]
        x_t = contexts[chosen_arm]

        # --- Simulate correctness using 2PL ---
        a = float(chosen_item["discrimination"])
        b = float(chosen_item["difficulty"])
        p_correct = logistic(a * (student.ability_est - b))
        correct = (np.random.rand() < p_correct)

        # Reward + Bayesian update
        reward, posterior = compute_reward(student, chosen_item, correct)
        bandit.update(chosen_arm, x_t, reward)
        student.bayes_update(chosen_item, correct, posterior)

        # Logging
        log_rows.append({
            "step": t + 1,
            "item_id": chosen_arm,
            "subject": subject,
            "correct": int(correct),
            "reward": reward,
            "ability": student.ability_est,
            "sem": student.sem,
            "p_correct": p_correct
        })

        if verbose:
            print(f"Q{t+1}: {chosen_arm} | subj={subject} "
                  f"| reward={reward:.3f} | correct={correct} "
                  f"| ability={student.ability_est:.2f} | SEM={student.sem:.2f}")

        if student.sem < SEM_THRESHOLD:
            if verbose:
                print("Stopping: SEM threshold reached.")
            break

    # Save session log
    if save_log:
        os.makedirs(LOG_DIR, exist_ok=True)
        date_str = datetime.date.today().strftime("%Y-%m-%d")
        log_file = os.path.join(LOG_DIR, f"session_{date_str}_{subject}_{seed}.csv")
        pd.DataFrame(log_rows).to_csv(log_file, index=False)
        if verbose:
            print(f"Session log saved: {log_file}")

    return log_rows

# ---------------- MAIN ----------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["demo", "batch"], default="demo")
    parser.add_argument("--subject", type=str, default="math_items")
    parser.add_argument("--n_sessions", type=int, default=5)
    args = parser.parse_args()

    items = pd.read_csv(ITEMS_PATH)
    subjects = items["subject_area"].unique()

    if args.mode == "demo":
        # single run for one subject
        subj_items = items[items["subject_area"] == args.subject].reset_index(drop=True)
        run_session(subj_items, args.subject, seed=RANDOM_SEED, verbose=True)

    elif args.mode == "batch":
        for subj in subjects:
            subj_items = items[items["subject_area"] == subj].reset_index(drop=True)
            for i in range(args.n_sessions):
                seed = RANDOM_SEED + i
                run_session(subj_items, subj, seed, save_log=True, verbose=False)
            print(f"Finished {args.n_sessions} sessions for {subj}")

if __name__ == "__main__":
    main()