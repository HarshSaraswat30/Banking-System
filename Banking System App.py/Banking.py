import os

FILE_NAME = "account.txt"

# -------------------------------
# Create account file if missing
# -------------------------------
def initialize_account():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            file.write("0")


# -------------------------------
# Read Balance
# -------------------------------
def read_balance():
    try:
        with open(FILE_NAME, "r") as file:
            balance = file.read().strip()

            if balance == "":
                return 0.0

            return float(balance)

    except:
        return 0.0


# -------------------------------
# Write Balance
# -------------------------------
def write_balance(balance):
    with open(FILE_NAME, "w") as file:
        file.write(str(balance))


# -------------------------------
# Deposit
# -------------------------------
def deposit():

    try:
        amount = float(input("\nEnter Deposit Amount : ₹"))

        if amount <= 0:
            print("❌ Amount must be greater than zero.")
            return

        balance = read_balance()

        balance += amount

        write_balance(balance)

        print("✅ Deposit Successful.")
        print("Current Balance = ₹", balance)

    except ValueError:
        print("❌ Invalid Amount.")


# -------------------------------
# Withdraw
# -------------------------------
def withdraw():

    try:
        amount = float(input("\nEnter Withdraw Amount : ₹"))

        if amount <= 0:
            print("❌ Amount must be greater than zero.")
            return

        balance = read_balance()

        if amount > balance:
            print("❌ Insufficient Balance.")
            return

        balance -= amount

        write_balance(balance)

        print("✅ Withdrawal Successful.")
        print("Remaining Balance = ₹", balance)

    except ValueError:
        print("❌ Invalid Amount.")


# -------------------------------
# Check Balance
# -------------------------------
def check_balance():

    balance = read_balance()

    print("\n==========================")
    print("Current Balance : ₹", balance)
    print("==========================\n")


# -------------------------------
# Menu
# -------------------------------
def menu():

    initialize_account()

    while True:

        print("\n==============================")
        print("      BANKING SYSTEM")
        print("==============================")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Exit")
        print("==============================")

        choice = input("Enter Choice : ")

        if choice == "1":
            deposit()

        elif choice == "2":
            withdraw()

        elif choice == "3":
            check_balance()

        elif choice == "4":
            print("\nThank You for Using Banking System.")
            break

        else:
            print("❌ Invalid Choice.")


# -------------------------------
# Main
# -------------------------------
menu()