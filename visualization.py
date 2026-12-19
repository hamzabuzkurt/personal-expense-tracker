
import pandas as pd
import matplotlib.pyplot as plt

# Read expense data
data = pd.read_csv("expenses.csv")

# Convert date column
data["date"] = pd.to_datetime(data["date"])

# 1. Category-wise Spending
category_spending = data.groupby("category")["amount_pkr"].sum()

plt.figure(figsize=(9, 5))
category_spending.plot(kind="bar")

plt.title("Spending Per Category")
plt.xlabel("Category")
plt.ylabel("Amount (PKR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 2. Monthly Spending
data["month"] = data["date"].dt.to_period("M")

monthly_spending = data.groupby("month")["amount_pkr"].sum()

plt.figure(figsize=(8, 5))
monthly_spending.plot(kind="bar")

plt.title("Monthly Spending")
plt.xlabel("Month")
plt.ylabel("Amount (PKR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# 3. Cash vs Online Spending
payment_spending = data.groupby("payment_mode")["amount_pkr"].sum()

plt.figure(figsize=(7, 7))
payment_spending.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Cash vs Online Spending")
plt.ylabel("")
plt.tight_layout()
plt.show()
