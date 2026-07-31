# ============================================================
# PROJECT : Jewellery Business Intelligence
# FILE    : feature_engineering_advanced.py
# AUTHOR  : Sohel Shaikh
# ============================================================

# ==============================
# Import Required Libraries
# ==============================

import pandas as pd
import numpy as np
import warnings

warnings.filterwarnings("ignore")

# ==============================
# Load Dataset
# ==============================

df = pd.read_excel(
    r"C:\Users\Admin\OneDrive\Desktop\Jewellery BI\Datasets\MK_Jewellery_Feature_Engineered.xlsx"
)

print("="*70)
print("Advanced Feature Engineering")
print("="*70)

print("Dataset Loaded Successfully!")

# ==============================
# Convert Purchase Date
# ==============================

df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

# ============================================================
# 1. Customer Lifetime Value (CLV)
# ============================================================

df["Customer_Lifetime_Value"] = (
    df.groupby("Customer_ID")["Revenue"].transform("sum")
)

print("✓ Customer Lifetime Value Created")

# ============================================================
# 2. Purchase Frequency
# ============================================================

df["Purchase_Frequency"] = (
    df.groupby("Customer_ID")["Transaction_ID"].transform("count")
)

print("✓ Purchase Frequency Created")

# ============================================================
# 3. High Value Customer Flag
# ============================================================

average_clv = df["Customer_Lifetime_Value"].mean()

df["High_Value_Customer"] = np.where(
    df["Customer_Lifetime_Value"] >= average_clv,
    "Yes",
    "No"
)

print("✓ High Value Customer Feature Created")

# ============================================================
# 4. Festival Season Flag
# ============================================================

df["Festival_Season"] = np.where(
    df["Festival"].str.lower() == "none",
    "No",
    "Yes"
)

print("✓ Festival Season Feature Created")

# ============================================================
# 5. Profit Category
# ============================================================

df["Profit_Category"] = pd.qcut(
    df["Profit"],
    q=3,
    labels=["Low", "Medium", "High"]
)

print("✓ Profit Category Created")

# ============================================================
# 6. Revenue Category
# ============================================================

df["Revenue_Category"] = pd.qcut(
    df["Revenue"],
    q=3,
    labels=["Low", "Medium", "High"]
)

print("✓ Revenue Category Created")

# ============================================================
# 7. Profit Per Item
# ============================================================

df["Profit_Per_Item"] = df["Profit"] / df["Quantity"]

print("✓ Profit Per Item Created")

# ============================================================
# 8. Discount Category
# ============================================================

df["Discount_Category"] = pd.cut(
    df["Discount_Percent"],
    bins=[0,10,20,100],
    labels=["Low","Medium","High"],
    include_lowest=True
)

print("✓ Discount Category Created")

# ============================================================
# 9. Customer Average Spending
# ============================================================

df["Customer_Avg_Spending"] = (
    df.groupby("Customer_ID")["Revenue"].transform("mean")
)

print("✓ Customer Average Spending Created")

# ============================================================
# 10. Repeat Customer
# ============================================================

df["Repeat_Customer"] = np.where(
    df["Purchase_Frequency"] > 1,
    "Yes",
    "No"
)

print("✓ Repeat Customer Feature Created")

# ============================================================
# Display New Features
# ============================================================

print("\n")
print("="*70)
print("New Features Added")
print("="*70)

new_features = [
    "Customer_Lifetime_Value",
    "Purchase_Frequency",
    "High_Value_Customer",
    "Festival_Season",
    "Profit_Category",
    "Revenue_Category",
    "Profit_Per_Item",
    "Discount_Category",
    "Customer_Avg_Spending",
    "Repeat_Customer"
]

for feature in new_features:
    print(feature)

# ============================================================
# Display Dataset
# ============================================================

print("\nFirst 5 Records")
print(df.head())

# ============================================================
# Save Dataset
# ============================================================

output_path = r"C:\Users\Admin\OneDrive\Desktop\Jewellery BI\Datasets\MK_Jewellery_Advanced_Features.xlsx"

df.to_excel(output_path, index=False)

print("\n")
print("="*70)
print("Advanced Feature Engineered Dataset Saved Successfully!")
print(output_path)
print("="*70)
