import sqlite3
import database


DB_NAME = 'bank.db'


def create_account(name, balance):
    connection = database.get_connection() #This is calling get connection from database.py
    cursor = connection.cursor()

    # Insert new account into accounts table
    cursor.execute('''
        INSERT INTO accounts (name, balance) VALUES (?, ?) 
    ''', (name, balance))
    account_id = cursor.lastrowid #returns the ID that was just assigned
# The questionsmarks are the perameters when creating the account.
    connection.commit()#Saves in the file.
    connection.close() 
    print(f"Account created successfully. Account ID {account_id}.")
    return account_id


def deposit(account_id, amount):
    connection = database.get_connection()
    cursor = connection.cursor()

    # Get current balance
    result = cursor.execute('''
        SELECT balance FROM accounts WHERE id = ?
    ''', (account_id,)).fetchone() #Gets only one record, current balance.

    if result is None: #If nothing is found then prints following.
        print("Account not found.")
        connection.close()
        return

    new_balance = result[0] + amount #[0] means the first column value, adding it to the deposited amount

    # Update balance
    cursor.execute('''
        UPDATE accounts SET balance = ? WHERE id = ?
    ''', (new_balance, account_id)) #Here, the statement finds record for the given id and updates with the new balance

 

    connection.commit()
    connection.close()
    print(f"Deposit successful, The new balance is: ${new_balance:.2f}") #this makes sure it is only 2 decimal places.


def withdraw(account_id, amount):
    connection = database.get_connection()
    cursor = connection.cursor()

    # Get current balance
    result = cursor.execute('''
        SELECT balance FROM accounts WHERE id = ?
    ''', (account_id,)).fetchone()

    if result is None:
        print("Account not found.")
        connection.close()
        return

    # Check if enough funds
    if result[0] < amount:
        print(f"Insufficient funds. Current balance: ${result[0]:.2f}")
        connection.close()
        return #This statement checks if you have enough funds.

    new_balance = result[0] - amount #creates the new balance through substracting the withdraw amt

    # Update balance
    cursor.execute('''
        UPDATE accounts SET balance = ? WHERE id = ?
    ''', (new_balance, account_id)) # Updates the account table, with the new balance amount for the given account id



    connection.commit() # Save update to the transaction table.
    connection.close()
    print(f"Withdrawal successful. New balance: ${new_balance:.2f}")


def check_balance(account_id):
    connection = database.get_connection()
    cursor = connection.cursor()

    # Get account name and balance
    result = cursor.execute('''
        SELECT name, balance FROM accounts WHERE id = ?
    ''', (account_id,)).fetchone()

    connection.close()

    if result is None:
        print("Account not found.")
    else:
        print(f"balance: ${result[1]:.2f}")# Prints the second column value which is the balance.

# Gets all the acounts within the table.
def list_accounts():
    connection = database.get_connection()
    cursor = connection.cursor()

    # Get all accounts
    results = cursor.execute('''
        SELECT * FROM accounts
    ''') 
    

    print("Account List:")
    for row in results:
        print(f"  ID: {row[0]}  Name: {row[1]}  Balance: ${row[2]:.2f}")
        # This prints account id name and balance of each person.
    return 1
    connection.close()

