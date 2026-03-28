from src.transaction import Transaction
import sqlite3
import os
from pathlib import Path

DB_PATH = Path("simple_finance_tracker.db")

def init_db():
    """
    Initailiza database with a transaction table.
    """
    if not DB_PATH.exists():
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        #Create table
        cursor.execute('''
                       CREATE TABLE IF NOT EXISTS transactions (
                           id INTEGER PRIMARY KEY AUTOINCREMENT,
                           date TEXT NOT NULL,
                           amount REAL NOT NULL,
                           description TEXT,
                           category TEXT DEFAULT 'Other'
                           )''')
        
        conn.commit()
        conn.close()
        print("Database Initialized Sucessfully!")
    else:
        print("Database already exists.")

def add_transaction(transaction: Transaction) -> None:
    """
    Save a transaction to the database (e.g., SQLite).

    Args:
        transaction (Transaction): _description_
    """
    print(f"Saving transaction: {transaction}")