import json
import os

FILE_NAME = "expenses.json"

# Load existing expenses
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter expense category: ")
        amount = float(input("Enter expense amount: "))

        expense = {
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)

        print("\nExpense Added Successfully!")

    elif choice == "2":
        if not expenses:
            print("\nNo expenses to display.")
        else:
            print("\n===== ALL EXPENSES =====")

            for expense in expenses:
                print(
                    "Category:",
                    expense["category"],
                    "| Amount:",
                    expense["amount"]
                )

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print("\nTotal Expense:", total)

    elif choice == "4":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("\nInvalid choice! Please try again.")