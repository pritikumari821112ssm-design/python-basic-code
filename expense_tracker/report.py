import sqlite3

def view_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    print("\n========== ALL EXPENSES ==========")

    if not records:
        print("No expenses found.")
    else:
        print(f"{'ID':<5}{'TITLE':<20}{'AMOUNT':<10}{'CATEGORY':<15}{'DATE'}")
        print("-" * 60)

        for record in records:
            print(f"{record[0]:<5}{record[1]:<20}{record[2]:<10}{record[3]:<15}{record[4]}")

    conn.close()