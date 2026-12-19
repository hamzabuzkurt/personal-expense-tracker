
import pandas as pd

# Function to add a new expense
def add_expense():

    print("\n===== ADD NEW EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    item = input("Enter item name: ")
    amount = float(input("Enter amount (PKR): "))
    payment_mode = input("Payment mode (Cash/Online): ").capitalize()

    # Create a new expense record
    new_expense = {
        "date": date,
        "category": category,
        "item": item,
        "amount_pkr": amount,
        "payment_mode": payment_mode
    }

    # Convert record into DataFrame
    new_data = pd.DataFrame([new_expense])

    # Save expense into CSV
    new_data.to_csv(
        "expenses.csv",
        mode="a",
        header=False,
        index=False
    )

    print("\nExpense added successfully!")


# Run function
add_expense()

import pandas as pd

# Function to add a new expense
def add_expense():

    print("\n===== ADD NEW EXPENSE =====")

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    item = input("Enter item name: ")
    amount = float(input("Enter amount (PKR): "))
    payment_mode = input("Payment mode (Cash/Online): ").capitalize()

    # Create a new expense record
    new_expense = {
        "date": date,
        "category": category,
        "item": item,
        "amount_pkr": amount,
        "payment_mode": payment_mode
    }

    # Convert record into DataFrame
    new_data = pd.DataFrame([new_expense])

    # Save expense into CSV
    new_data.to_csv(
        "expenses.csv",
        mode="a",
        header=False,
        index=False
    )

    print("\nExpense added successfully!")


# Run function
add_expense()
