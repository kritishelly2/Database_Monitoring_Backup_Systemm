# ==========================================================
# PROJECT : Database Monitoring & Backup Automation System
# MODULE  : 01 - Load Real Banking Dataset
# AUTHOR  : Kriti Shelly
# ==========================================================

# -----------------------------
# Import Required Libraries
# -----------------------------
import pandas as pd
import os

# -----------------------------
# Dataset Path
# -----------------------------
dataset_path = os.path.join(
    "..",
    "database",
    "dataset",
    "bank-full.csv"
)

print("=" * 70)
print("DATABASE MONITORING & BACKUP AUTOMATION SYSTEM")
print("=" * 70)

print("\nLoading Banking Dataset...")

# -----------------------------
# Load Dataset
# -----------------------------
try:

    # UCI dataset uses semicolon (;)
    df = pd.read_csv(dataset_path, sep=";")

    print("\nDataset Loaded Successfully!")

    print("\nDataset Shape")
    print("----------------")
    print(df.shape)

    print("\nTotal Rows :", df.shape[0])
    print("Total Columns :", df.shape[1])

except Exception as e:

    print("\nError while loading dataset")
    print(e)
