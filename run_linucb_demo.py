#!/usr/bin/env python3
"""
Demo of Contextual Bandit (LinUCB) for Adaptive Testing
Based on Sections 3.3.3 - 3.3.6 of methodology.
"""

import numpy as np
import pandas as pd
import random
from sklearn.preprocessing import StandardScaler
import datetime, os

# ---------------- CONFIG ----------------
ITEMS_PATH = "data/items.csv"
ID_COL = "No_Butir_Soal"
FEATURE_COLS = ["difficulty", "discrimination"]  # item features only
ALPHA = 0.3              # exploration parameter
MAX_ITEMS = 20           # stopping criterion
SEM_THRESHOLD = 0.30     # stopping criterion
RANDOM_SEED = 42

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# ---------------- STUDENT MODEL ----------------
class Student:
    def __init__(self, ability_est=0.0, sem=1.0):
        self.ability_est = ability_est
        self.sem = sem
        self.history = []

    def update(self, item, correct):
        """
        Update ability estimate + SEM (simplified).
        """
        # shrink SEM gradually
        self.sem *= 0.9

        # update ability estimate: move toward item difficulty
        diff = item["difficulty"]
        lr = 0.3 if correct else -0.2
        self.ability_est += lr * (diff - self.ability_est)

        # record history
        self.history.append({"item": item[ID_COL], "correct": correct})


# ---------------- CONTEXT FUNCTIONS ----------------
def build_context(student, item):
    """
    Combine student state and item features into one context vector.
    """
    item_feats = item[FEATURE_COLS].values.astype(float)
    student_feats = np.array([student.ability_est, student.sem])
    return np.concatenate([student_feats, item_feats])


def compute_reward(student, item, correct):
    """
    Proxy for information gain:
    - Higher if ability ~ item difficulty
    - Penalize if mismatch
    """
    ability_est = student.ability_est
    diff = item["difficulty"]

    if correct:
        reward = 1 - abs(ability_est - diff)
    else:
        reward = -abs(ability_est - diff)
    return reward


# ---------------- LINUCB ----------------
class LinUCB:
    def __init__(self, d, alpha=0.3):
        self.d = d
        self.alpha = alpha
        self.A = np.identity(d)
        self.b = np.zeros((d, 1))

    def select(self, contexts):
        p_vals = []
        A_inv = np.linalg.inv(self.A)
        theta = A_inv @ self.b
        for x in contexts:
            x = x.reshape(-1, 1)
            p = (theta.T @ x)[0, 0] + self.alpha * np.sqrt(x.T @ A_inv @ x)
            p_vals.append(p)
        return np.argmax(p_vals)

    def update(self, x, reward):
        x = x.reshape(-1, 1)
        self.A += x @ x.T
        self.b += reward * x


# ---------------- MAIN DEMO ----------------
def main():
    # Load items
    items = pd.read_csv(ITEMS_PATH)
    assert all(c in items.columns for c in [ID_COL] + FEATURE_COLS), "Check items.csv columns"

    SUBJECT = "math_items"   # change per test run

    # Filter items for this subject
    items = pd.read_csv(ITEMS_PATH)
    items = items[items["subject_area"] == SUBJECT].reset_index(drop=True)

    # Scale item features
    scaler = StandardScaler()
    items[FEATURE_COLS] = scaler.fit_transform(items[FEATURE_COLS])

    # Init student + bandit
    student = Student()
    d = 2 + len(FEATURE_COLS)  # 2 student feats + item feats
    bandit = LinUCB(d=d, alpha=ALPHA)

    print("=== Starting Adaptive Test ===")

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(
        log_dir,
        f"session_{datetime.date.today()}_{SUBJECT}.csv"
    )
    log_rows = []

    for t in range(MAX_ITEMS):
        # Build contexts for all available items
        contexts = [build_context(student, item) for _, item in items.iterrows()]
        chosen_idx = bandit.select(contexts)
        chosen_item = items.iloc[chosen_idx]

        # Simulate answer: prob(correct) higher if ability close to difficulty
        p_correct = max(0.1, 1 - abs(student.ability_est - chosen_item["difficulty"]))
        correct = np.random.rand() < p_correct

        # Compute reward
        x_t = contexts[chosen_idx]
        reward = compute_reward(student, chosen_item, correct)

        # Update bandit + student
        bandit.update(x_t, reward)
        student.update(chosen_item, correct)

        log_rows.append({
            "step": t+1,
            "item_id": chosen_item[ID_COL],
            "subject": SUBJECT,
            "correct": correct,
            "reward": reward,
            "ability": student.ability_est,
            "sem": student.sem
        })

        print(f"Q{t+1}: {chosen_item[ID_COL]} | subj={chosen_item.get('subject_area','?')} "
              f"| pred reward={reward:.3f} | correct={correct} | ability={student.ability_est:.2f} | SEM={student.sem:.2f}")

        # --- Stopping Criteria ---
        if student.sem < SEM_THRESHOLD:
            print("Stopping: SEM threshold reached.")
            break

    print("=== Test Finished ===")
    print("Final ability estimate:", round(student.ability_est, 3))
    print("Items answered:", len(student.history))
    pd.DataFrame(log_rows).to_csv(log_file, index=False)


if __name__ == "__main__":
    main()