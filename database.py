# database.py
import sqlite3

DB_name = r"C:\Users\zainr\elite102_banking_app\bank.db"   #specifies where the databse is going to be created

def get_connection():
    return sqlite3.connect(DB_name) #makes a connection between the database and the code

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    print("Create Tables")

    # Accounts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS accounts (
            id        INTEGER PRIMARY KEY AUTOINCREMENT ,
            name      TEXT ,
            balance   REAL    
        )
    ''')

    # Transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id          INTEGER PRIMARY KEY AUTOINCREMENT ,
            account_id  INTEGER ,
            type        TEXT    ,  
            amount      REAL    

        )
    ''')

    conn.commit()   
    conn.close()

 