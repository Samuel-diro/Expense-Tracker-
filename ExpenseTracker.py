import json

# ===========================
# Expense Tracker System
# ===========================

expenses = []


# Load data from file
def load_data():
    global expenses
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []


# Save data to file
def save_data():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)
    print("\nExpenses saved successfully.")


# Add expense
def add_expense():
    print("\n=== Add Expense ===")

    eid = int(input("Enter Expense ID: "))
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    amount = float(input("Enter Amount: "))

    expense = {
        "id": eid,
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully.")


# View all expenses
def view_expenses():
    print("\n=== Expense List ===")

    if len(expenses) == 0:
        print("No expenses found.")
        return

    print("-" * 80)
    print(f"{'ID':<6}{'Date':<15}{'Category':<20}{'Description':<25}{'Amount'}")
    print("-" * 80)

    total = 0

    for expense in expenses:
        print(
            f"{expense['id']:<6}"
            f"{expense['date']:<15}"
            f"{expense['category']:<20}"
            f"{expense['description']:<25}"
            f"{expense['amount']:.2f}"
        )
        total += expense["amount"]

    print("-" * 80)
    print(f"Total Expense: {total:.2f}")


# Search expense
def search_expense():
    print("\n=== Search Expense ===")

    eid = int(input("Enter Expense ID: "))

    for expense in expenses:
        if expense["id"] == eid:
            print("\nExpense Found")
            print(expense)
            return

    print("Expense not found.")


# Update expense
def update_expense():
    print("\n=== Update Expense ===")

    eid = int(input("Enter Expense ID: "))

    for expense in expenses:
        if expense["id"] == eid:

            print("Leave blank to keep the current value.")

            date = input(f"New Date ({expense['date']}): ")
            category = input(f"New Category ({expense['category']}): ")
            description = input(f"New Description ({expense['description']}): ")
            amount = input(f"New Amount ({expense['amount']}): ")

            if date != "":
                expense["date"] = date

            if category != "":
                expense["category"] = category

            if description != "":
                expense["description"] = description

            if amount != "":
                expense["amount"] = float(amount)

            print("Expense updated successfully.")
            return

    print("Expense not found.")


# Delete expense
def delete_expense():
    print("\n=== Delete Expense ===")

    eid = int(input("Enter Expense ID: "))

    for expense in expenses:
        if expense["id"] == eid:
            expenses.remove(expense)
            print("Expense deleted successfully.")
            return

    print("Expense not found.")


# Show total expense
def total_expense():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Expense: {total:.2f}")


# Main Program
load_data()

while True:

    print("\n===============================")
    print("      EXPENSE TRACKER")
    print("===============================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. Show Total Expense")
    print("7. Save Data")
    print("8. Reload Data")
    print("9. Exit")
    print("===============================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        update_expense()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        total_expense()

    elif choice == "7":
        save_data()

    elif choice == "8":
        load_data()
        print("Data loaded successfully.")

    elif choice == "9":
        save_data()
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice! Please try again.")