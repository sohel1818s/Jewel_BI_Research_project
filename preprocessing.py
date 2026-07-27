# ============================================================
# PROJECT : Jewellery Business Intelligence
# FILE    : preprocessing.py
# AUTHOR  : Sohel Shaikh

# Import Required Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

import warnings
warnings.filterwarnings("ignore")

# ==============================
# Load Dataset
# ==============================

print("="*70)
print("Loading Dataset...")
print("="*70)

df = pd.read_excel("Datasets\MK_Jewellery_Dataset.xlsx")

print("Dataset Loaded Successfully\n")

# ==============================
# Display Dataset
# ==============================

print("="*70)
print("First 5 Records")
print("="*70)

print(df.head())

print("\n")

print("="*70)
print("Last 5 Records")
print("="*70)

print(df.tail())

# ==============================
# Dataset Shape
# ==============================

print("\n")

print("="*70)
print("Dataset Shape")
print("="*70)

print(df.shape)

rows, columns = df.shape

print(f"Rows    : {rows}")
print(f"Columns : {columns}")

# ==============================
# Column Names
# ==============================

print("\n")

print("="*70)
print("Column Names")
print("="*70)

for col in df.columns:
    print(col)

# ==============================
# Dataset Information
# ==============================

print("\n")

print("="*70)
print("Dataset Information")
print("="*70)

print(df.info())

# ==============================
# Data Types
# ==============================

print("\n")

print("="*70)
print("Data Types")
print("="*70)

print(df.dtypes)

# ==============================
# Statistical Summary
# ==============================

print("\n")

print("="*70)
print("Statistical Summary")
print("="*70)

print(df.describe())

# ==============================
# Statistical Summary (Object)
# ==============================

print("\n")

print("="*70)
print("Categorical Summary")
print("="*70)

print(df.describe(include="object"))

# ==============================
# Check Missing Values
# ==============================

print("\n")

print("="*70)
print("Missing Values")
print("="*70)

print(df.isnull().sum())

# Total Missing Values

missing = df.isnull().sum().sum()

print("\nTotal Missing Values :", missing)

# ==============================
# Missing Value Percentage
# ==============================

missing_percent = (df.isnull().sum()/len(df))*100

print("\n")

print("="*70)
print("Missing Value Percentage")
print("="*70)

print(missing_percent)

# ==============================
# Missing Value Heatmap
# ==============================

plt.figure(figsize=(12,6))

sns.heatmap(df.isnull(),
            cbar=False,
            cmap="viridis")

plt.title("Missing Value Heatmap")

plt.show()

# ==============================
# Fill Missing Values
# ==============================

numeric_columns = df.select_dtypes(include=np.number).columns

df[numeric_columns] = df[numeric_columns].fillna(
    df[numeric_columns].median()
)

categorical_columns = df.select_dtypes(include="object").columns

df[categorical_columns] = df[categorical_columns].fillna("Unknown")

print("\nMissing Values After Filling")

print(df.isnull().sum())

# ==============================
# Check Duplicate Records
# ==============================

print("\n")

print("="*70)
print("Duplicate Records")
print("="*70)

duplicates = df.duplicated().sum()

print("Duplicate Rows :", duplicates)

# Remove Duplicates

df = df.drop_duplicates()

print("\nDataset Shape After Removing Duplicates")

print(df.shape)

# ==============================
# Convert Date Column
# ==============================

df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

print("\nPurchase_Date Converted Successfully")

print(df["Purchase_Date"].dtype)

# ==============================
# Save Clean Dataset
# ==============================

df.to_excel("Datasets\MK_Jewellery_Dataset.xlsx",
          index=False)

print("\n")

print("="*70)
print("Clean Dataset Saved Successfully")
print("="*70)

print(df.describe())




