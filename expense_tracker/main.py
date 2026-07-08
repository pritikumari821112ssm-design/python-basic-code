from database import connect_db
from expense import add_expense, delete_expense
from report import view_expenses

connect_db()

while True:
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        title = input("Enter Expense Title: ")
        amount = float(input("Enter Amount: "))
        category = input("Enter Category: ")
        date = input("Enter Date (DD-MM-YYYY): ")

        add_expense(title, amount, category, date)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        expense_id = int(input("Enter Expense ID to Delete: "))
        delete_expense(expense_id)

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")