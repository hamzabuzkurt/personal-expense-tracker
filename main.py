
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# PERSONAL EXPENSE TRACKER
# ==========================================

# Project file location
FILE_PATH = Path(__file__).resolve().parent / "expenses.csv"

COLUMNS = [
    "date",
    "category",
    "item",
    "amount_pkr",
    "payment_mode"
]


# ==========================================
# 1. LOAD EXPENSE DATA
# ==========================================

def load_expenses():

    if not FILE_PATH.exists():
        pd.DataFrame(columns=COLUMNS).to_csv(
            FILE_PATH, index=False
        )

    try:
        df = pd.read_csv(FILE_PATH)
    except pd.errors.EmptyDataError:
        df = pd.DataFrame(columns=COLUMNS)

    missing = [col for col in COLUMNS if col not in df.columns]

    if missing:
        print("Error: expenses.csv has an incorrect format.")
        return pd.DataFrame(columns=COLUMNS)

    df["amount_pkr"] = pd.to_numeric(
        df["amount_pkr"], errors="coerce"
    )

    return df


# ==========================================
# 2. ADD NEW EXPENSE
# ==========================================

def add_expense():

    print("\n========== ADD NEW EXPENSE ==========")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            pd.to_datetime(date, format="%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Example: 2026-12-19")

    while True:
        category = input("Enter category: ").strip()

        if category:
            break

        print("Category cannot be empty.")

    while True:
        item = input("Enter item name: ").strip()

        if item:
            break

        print("Item name cannot be empty.")

    while True:
        try:
            amount = float(input("Enter amount (PKR): "))

            if amount > 0:
                break

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

    while True:
        payment_mode = input(
            "Payment mode (Cash/Online): "
        ).strip().capitalize()

        if payment_mode in ["Cash", "Online"]:
            break

        print("Please enter Cash or Online.")

    new_expense = pd.DataFrame([{
        "date": date,
        "category": category,
        "item": item,
        "amount_pkr": amount,
        "payment_mode": payment_mode
    }])

    new_expense.to_csv(
        FILE_PATH,
        mode="a",
        header=not FILE_PATH.exists() or FILE_PATH.stat().st_size == 0,
        index=False
    )

    print("\nExpense added successfully!")


# ==========================================
# 3. VIEW ALL EXPENSES
# ==========================================

def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    df = load_expenses()

    if df.empty:
        print("No expenses found.")
        return

    print(df.to_string(index=False))

    print("\nTotal Records:", len(df))
    print("Total Spending: PKR", df["amount_pkr"].sum())


# ==========================================
# 4. ANALYZE EXPENSES
# ==========================================

def analyze_expenses():

    print("\n========== EXPENSE ANALYSIS ==========")

    df = load_expenses()

    if df.empty:
        print("No expenses available for analysis.")
        return

    df = df.dropna(subset=["amount_pkr"])

    if df.empty:
        print("No valid expense amounts found.")
        return

    # Total spending
    total = df["amount_pkr"].sum()

    print("\n1. Total Spending:")
    print(f"PKR {total:,.2f}")

    # Category-wise spending
    print("\n2. Category-wise Spending:")

    category_total = df.groupby(
        "category"
    )["amount_pkr"].sum()

    print(category_total.to_string())

    # Monthly spending
    print("\n3. Monthly Spending:")

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    monthly = df.dropna(subset=["date"]).copy()

    monthly["month"] = monthly["date"].dt.to_period("M")

    monthly_total = monthly.groupby(
        "month"
    )["amount_pkr"].sum()

    print(monthly_total.to_string())

    # Biggest expense
    print("\n4. Biggest Expense:")

    biggest = df.loc[df["amount_pkr"].idxmax()]

    print("Item:", biggest["item"])
    print("Category:", biggest["category"])
    print(f"Amount: PKR {biggest['amount_pkr']:,.2f}")

    # Payment method analysis
    print("\n5. Payment Method Analysis:")

    payment_total = df.groupby(
        "payment_mode"
    )["amount_pkr"].sum()

    print(payment_total.to_string())

    print("\n6. Payment Percentages:")

    if total > 0:
        for method, amount in payment_total.items():

            percentage = (amount / total) * 100

            print(f"{method}: {percentage:.2f}%")


# ==========================================
# 5. GENERATE CHARTS
# ==========================================

def show_charts():

    print("\n========== EXPENSE CHARTS ==========")

    df = load_expenses()

    df = df.dropna(subset=["amount_pkr"])

    if df.empty:
        print("No data available for charts.")
        return

    # Prepare monthly data
    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    monthly = df.dropna(subset=["date"]).copy()

    monthly["month"] = monthly["date"].dt.to_period("M")

    # Category data
    category_data = df.groupby(
        "category"
    )["amount_pkr"].sum()

    # Monthly data
    monthly_data = monthly.groupby(
        "month"
    )["amount_pkr"].sum()

    # Payment data
    payment_data = df.groupby(
        "payment_mode"
    )["amount_pkr"].sum()

    # Create three charts
    fig, axes = plt.subplots(1, 3, figsize=(17, 5))

    # Chart 1: Category spending
    category_data.plot(
        kind="bar",
        ax=axes[0],
        title="Spending by Category"
    )

    axes[0].set_ylabel("Amount (PKR)")
    axes[0].set_xlabel("Category")
    axes[0].tick_params(axis="x", rotation=45)

    # Chart 2: Monthly spending
    monthly_data.plot(
        kind="bar",
        ax=axes[1],
        title="Monthly Spending"
    )

    axes[1].set_ylabel("Amount (PKR)")
    axes[1].set_xlabel("Month")
    axes[1].tick_params(axis="x", rotation=45)

    # Chart 3: Payment method
    if payment_data.sum() > 0:
        payment_data.plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=axes[2],
            title="Cash vs Online Spending"
        )

        axes[2].set_ylabel("")

    else:
        axes[2].set_title("No Payment Data")

    plt.tight_layout()
    plt.show()


# ==========================================
# 6. MAIN MENU
# ==========================================

def main():

    while True:

        print("\n")
        print("=" * 45)
        print("       PERSONAL EXPENSE TRACKER")
        print("=" * 45)

        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Analyze Expenses")
        print("4. Show Expense Charts")
        print("5. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            analyze_expenses()

        elif choice == "4":

            show_charts()

        elif choice == "5":

            print("\nThank you for using Personal Expense Tracker!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid choice! Please select 1 to 5.")


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    main()


