import sqlite3

def add_expense(title, amount, category, date):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses(title, amount, category, date)
    VALUES (?, ?, ?, ?)
    """, (title, amount, category, date))

    conn.commit()
    conn.close()

    print("✅ Expense added successfully!")


def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))

    conn.commit()
    conn.close()

    print("✅ Expense deleted successfully!")


def update_expense(expense_id, title, amount, category, date):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE expenses
    SET title=?, amount=?, category=?, date=?
    WHERE id=?
    """, (title, amount, category, date, expense_id))

    conn.commit()
    conn.close()

    print("✅ Expense updated successfully!")