# ===========================
# ATM MACHINE PROJECT
# ===========================

balance = 5000
pin = "1234"

entered_pin = input("Enter ATM PIN: ")

if entered_pin == pin:

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print("Current Balance:", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            balance += amount
            print("Deposit Successful!")

        elif choice == "3":
            amount = float(input("Enter withdraw amount: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid Choice!")

else:
    print("Incorrect PIN!")