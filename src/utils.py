import pandas as pd
from src.transaction import Transaction
import os

def load_transaction_from_csv(file_path: str) -> list:
    """
    Load transactions from a CSV file and convert to Transaction objects.

    Args:
        file_path (str): _description_

    Returns:
        list: _description_
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    df = pd.read_csv(file_path)
    
    #Ensure column names match expected format
    df =  df.rename(columns={
        'date': 'date',
        'amount': 'amount',
        'description': 'description',
        'category': 'category'
    })
    
    transactions = []
    for _, row in df.iterrows():
        try:
            transaction = Transaction(date=row['date'], amount=float(row['amount']), description=str(row['description']), category=str(row['category']) if pd.notna(row['category']) else "Other")
            transactions.append(transaction)
        except Exception as e:
            print(f"Error creating transaction from row: {row} -> e")
            continue #Skip bad rows
        
    return transactions