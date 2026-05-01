import sqlite3
from database import create_tables
from README import create_account, deposit, withdraw, check_balance, list_accounts
import unittest
import sys
 
 
# This imports all the functions of banking into the main.py file.
def welcome():
    print("=" * 40)
    print("   Welcome to Bank Terminal")
    print("=" * 40)
 
def menu():
    print("\nWhat would you like to do?")
    print("1. Create a new account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Check balance")
    print("5. List all accounts")
    print("6. Exit")
 
def create_account_ui():
    name = input("What is your name: ")
    while name == "":  # Ensures user inputs a name
        print("A Name is needed.")
        name = input("What is your name: ")
 
    deposit_amount = input("What is your initial deposit: ")
    while not deposit_amount.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        deposit_amount = input("What is your initial deposit: ")
    deposit_amount = float(deposit_amount)
 
    create_account(name, deposit_amount)  # passes the values into the function
 
 
def deposit_ui():
    account_id_deposit = input("Enter your ID: ")
    while not account_id_deposit.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        account_id_deposit = input("Enter your ID: ")
    account_id_deposit = int(account_id_deposit)
 
    amount = input("Deposit amount: ")
    while not amount.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        amount = input("Deposit amount: ")
    amount = float(amount)
 
    deposit(account_id_deposit, amount)
 
def withdraw_ui():
    account_id_withdraw = input("Enter ID: ")
    while not account_id_withdraw.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        account_id_withdraw = input("Enter your ID: ")
    account_id_withdraw = int(account_id_withdraw)
 
    amount_withdraw = input("Withdraw amount: ")
    while not amount_withdraw.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        amount_withdraw = input("Withdraw amount: ")
    amount_withdraw = float(amount_withdraw)
 
    withdraw(account_id_withdraw, amount_withdraw)
 
def check_balance_ui():
    account_id_cb = input("Enter your ID: ")
    while not account_id_cb.isnumeric():  # Ensures user inputs a number
        print("Please enter a number.")
        account_id_cb = input("Enter your ID: ")
    account_id_cb = int(account_id_cb)
 
    check_balance(account_id_cb)
 
 
# Tests
def is_positive(n):
    return n > 0
 
class TestFunctions(unittest.TestCase):
 
    def test_create_account(self):
        self.assertIsNotNone(create_account("Test", 200.0))
 
    def test_list_accounts(self):
        self.assertIsNotNone(list_accounts(), "Test")  # Uses assertIsNotNone because we want it to return a value
 
    def test_deposit(self):
        self.assertIsNone(deposit(1, 100.00))  # Uses assertIsNone because deposit returns nothing
 
    def test_withdraw(self):
        self.assertIsNone(withdraw(1, 100.00))  # Uses assertIsNone because withdraw returns nothing
 
    def test_check_balance(self):
        self.assertEqual(check_balance(99), None)  # Uses assertEqual as it checks for an exact value of None
 
 
# Runs the tests
loader = unittest.TestLoader()
suite = loader.loadTestsFromTestCase(TestFunctions)
runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
runner.run(suite)
 
def main():
    welcome()
    create_tables()
    while True:  # Keep looping until user exits
        menu()
        choice = input("\nEnter your choice (1-6): ")
 
        if choice == "1":
            create_account_ui()
        elif choice == "2":
            deposit_ui()
        elif choice == "3":
            withdraw_ui()
        elif choice == "4":
            check_balance_ui()
        elif choice == "5":
            list_accounts()
        elif choice == "6":
            print("\nGoodbye!")
            break  # Exits the loop
        else:
            print("Invalid choice. Please enter 1-6.")
 
 
# This runs main() when you execute the file
if __name__ == "__main__":
    main()