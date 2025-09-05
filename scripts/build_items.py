#!/usr/bin/env python3
"""
Build a unified items.csv from multiple subject CSVs.

Steps:
1. Read all subject CSVs in data/raw/
2. Preprocess: drop outliers (IQR)
3. Feature engineering: keep difficulty, discrimination, subject_area
4. Scale numeric features
5. Fit GMM (global, across all subjects)
6. Save unified items.csv in data/
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.mixture import GaussianMixture
from pathlib import Path

# ---------------- CONFIG ----------------
RAW_DIR = Path("../data/raw")
PROC_DIR = Path("../data/processed")
OUT_PATH = Path("../data/items.csv")
N_CLUSTERS = 3
RANDOM_SEED = 42

PROC_DIR.mkdir(parents=True, exist_ok=True)
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# ---------------- HELPERS ----------------
def remove_outliers_iqr(df, cols):
    """Remove rows with outliers in given numeric columns using IQR method."""
    clean_df = df.copy()
    for col in cols:
        Q1 = clean_df[col].quantile(0.25)
        Q3 = clean_df[col].quantile(0.75)
        IQR = Q3 - Q1
        mask = (clean_df[col] >= Q1 - 1.5 * IQR) & (clean_df[col] <= Q3 + 1.5 * IQR)
        clean_df = clean_df[mask]
    return clean_df.reset_index(drop=True)

# ---------------- MAIN PIPELINE ----------------
def main():
    all_subjects = []
    
    # Load each subject file
    for csv_file in RAW_DIR.glob("*.csv"):
        subject = csv_file.stem  # filename without .csv
        df = pd.read_csv(csv_file)
        
        # Expecting columns: No_Butir_Soal, difficulty, discrimination
        assert {"No_Butir_Soal", "difficulty", "discrimination"}.issubset(df.columns), \
            f"{csv_file} missing required columns"
        
        # Add subject column
        df["subject_area"] = subject
        
        # Drop outliers
        df = remove_outliers_iqr(df, ["difficulty", "discrimination"])
        
        all_subjects.append(df)
    
    # Combine all subjects
    df_all = pd.concat(all_subjects, ignore_index=True)
    
    # Save a preprocessed copy
    df_all.to_csv(PROC_DIR / "all_subjects_preprocessed.csv", index=False)
    
    # Scale numeric features
    scaler = StandardScaler()
    df_all[["difficulty", "discrimination"]] = scaler.fit_transform(
        df_all[["difficulty", "discrimination"]]
    )
    
    # Fit global GMM
    X = df_all[["difficulty", "discrimination"]].values
    gmm = GaussianMixture(n_components=N_CLUSTERS, random_state=RANDOM_SEED)
    df_all["cluster"] = gmm.fit_predict(X)
    
    # Map clusters → Easy/Medium/Hard by mean difficulty
    cluster_means = df_all.groupby("cluster")["difficulty"].mean().sort_values()
    mapping = {
        cluster_means.index[0]: "Easy",
        cluster_means.index[1]: "Medium",
        cluster_means.index[2]: "Hard",
    }
    df_all["difficulty_cluster"] = df_all["cluster"].map(mapping)
    
    # Drop temporary cluster column
    df_all = df_all.drop(columns=["cluster"])
    
    # Save final items.csv
    df_all.to_csv(OUT_PATH, index=False)
    print(f"[OK] Saved unified items to {OUT_PATH}")

if __name__ == "__main__":
    main()