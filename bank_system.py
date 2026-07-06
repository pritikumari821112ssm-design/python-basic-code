# ===========================
# BANK MANAGEMENT SYSTEM
# ===========================

balance = 0

while True:
    print("\n===== BANK SYSTEM =====")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        print("Money deposited successfully!")

    elif choice == "2":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Money withdrawn successfully!")
        else:
            print("Insufficient balance!")

    elif choice == "3":
        print("Current Balance:", balance)

    elif choice == "4":
        print("Thank you for using Bank System!")
        break

    else:
        print("Invalid choice! Please try again.")