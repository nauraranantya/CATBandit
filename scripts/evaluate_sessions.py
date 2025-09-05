#!/usr/bin/env python3
"""
Evaluate and plot adaptive test sessions.
Combines evaluation metrics (SEM, efficiency, regret)
with visualization (SEM curves, item histograms, regret curves).
"""

import os, glob
import pandas as pd
import matplotlib.pyplot as plt

LOG_DIR = "logs/sessions"
SUMMARY_PATH = "data/evaluation_summary.csv"
PLOT_DIR = "data/plots"

# ---------------- METRICS ----------------
def compute_regret(df):
    # Achieved reward
    achieved = df["reward"].sum()
    # Approximate optimal: max reward per step (within session)
    step_max = df.groupby("step")["reward"].max().sum()
    return step_max - achieved

def evaluate_log(file_path):
    df = pd.read_csv(file_path)
    subject = df["subject"].iloc[0] if "subject" in df.columns else "Unknown"
    n_items = len(df)
    final_sem = df["sem"].iloc[-1]
    regret = compute_regret(df)
    return {
        "file": os.path.basename(file_path),
        "subject": subject,
        "n_items": n_items,
        "final_sem": final_sem,
        "regret": regret
    }

# ---------------- PLOTS ----------------
def plot_sem_curves(df):
    plt.figure()
    for subj, group in df.groupby("subject"):
        avg = group.groupby("step")["sem"].mean()
        plt.plot(avg.index, avg.values, label=subj)
    plt.xlabel("Step (Question)")
    plt.ylabel("SEM")
    plt.title("SEM Progression by Subject")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(PLOT_DIR, "sem_curves.png"))
    plt.close()

def plot_items_hist(df_eval):
    plt.figure()
    for subj, group in df_eval.groupby("subject"):
        plt.hist(group["n_items"], bins=range(0, 25, 2), alpha=0.5, label=subj)
    plt.xlabel("Number of Items")
    plt.ylabel("Frequency")
    plt.title("Test Lengths by Subject")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(PLOT_DIR, "items_hist.png"))
    plt.close()

def plot_regret(df):
    plt.figure()
    for subj, group in df.groupby("subject"):
        avg_regret = group.groupby("step")["reward"].max().cumsum() - group.groupby("step")["reward"].sum().cumsum()
        plt.plot(avg_regret.index, avg_regret.values, label=subj)
    plt.xlabel("Step (Question)")
    plt.ylabel("Cumulative Regret (approx.)")
    plt.title("Regret Curves by Subject")
    plt.legend()
    plt.grid()
    plt.savefig(os.path.join(PLOT_DIR, "regret.png"))
    plt.close()

# ---------------- MAIN ----------------
def main():
    log_files = glob.glob(os.path.join(LOG_DIR, "*.csv"))
    if not log_files:
        print("No logs found in logs/")
        return

    # --- evaluation ---
    results = [evaluate_log(f) for f in log_files]
    df_eval = pd.DataFrame(results)
    os.makedirs(os.path.dirname(SUMMARY_PATH), exist_ok=True)
    df_eval.to_csv(SUMMARY_PATH, index=False)

    summary = df_eval.groupby("subject").agg({
        "n_items": ["mean", "std"],
        "final_sem": ["mean", "std"],
        "regret": ["mean", "std"]
    })

    print("Evaluation summary saved to", SUMMARY_PATH)
    print("\n=== Per-session results ===")
    print(df_eval)
    print("\n=== Aggregate summary ===")
    print(summary)

    # --- plots ---
    all_logs = [pd.read_csv(f) for f in log_files]
    df_all = pd.concat(all_logs, ignore_index=True)
    os.makedirs(PLOT_DIR, exist_ok=True)

    plot_sem_curves(df_all)
    plot_items_hist(df_eval)
    plot_regret(df_all)

    print(f"Plots saved in {PLOT_DIR}/")

if __name__ == "__main__":
    main()