# ============================================================
# PROJECT : Jewellery Business Intelligence
# FILE    : bivariate_analysis.py
# AUTHOR  : Sohel Shaikh
# ============================================================

# ==============================
# Import Required Libraries
# ==============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

# ==============================
# Load Dataset
# ==============================

df = pd.read_excel(r"C:\Users\Admin\OneDrive\Desktop\Jewellery BI\Datasets\MK_Jewellery_Dataset.xlsx")

# ==============================
# Create Revenue Column
# ==============================

df["Revenue"] = df["Final_Price"] * df["Quantity"]

# ============================================================
# 1. Category vs Profit
# ============================================================

category_profit = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(9,5))

sns.barplot(
    x=category_profit.index,
    y=category_profit.values,
    palette="viridis"
)

plt.title("Category vs Profit")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# ============================================================
# 2. Festival vs Profit
# ============================================================

festival_profit = df.groupby("Festival")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))

sns.barplot(
    x=festival_profit.index,
    y=festival_profit.values,
    palette="Set2"
)

plt.title("Festival vs Profit")
plt.xlabel("Festival")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# ============================================================
# 3. Payment Mode vs Revenue
# ============================================================

payment_revenue = df.groupby("Payment_Mode")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))

sns.barplot(
    x=payment_revenue.index,
    y=payment_revenue.values,
    palette="coolwarm"
)

plt.title("Payment Mode vs Revenue")
plt.xlabel("Payment Mode")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()

# ============================================================
# 4. Sales Channel vs Profit
# ============================================================

plt.figure(figsize=(7,5))

sns.boxplot(
    data=df,
    x="Sales_Channel",
    y="Profit",
    palette="pastel"
)

plt.title("Sales Channel vs Profit")
plt.xlabel("Sales Channel")
plt.ylabel("Profit")

plt.tight_layout()
plt.show()

# ============================================================
# 5. Gender vs Final Price
# ============================================================

plt.figure(figsize=(7,5))

sns.boxplot(
    data=df,
    x="Gender",
    y="Final_Price",
    palette="Set3"
)

plt.title("Gender vs Final Price")
plt.xlabel("Gender")
plt.ylabel("Final Price")

plt.tight_layout()
plt.show()
