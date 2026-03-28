from datetime import datetime
from typing import Optional
import re

class Transaction:
    """
    Class representing a single financial transaction.
    
    This is the core data model for every transaction in the app.
    It supports validation, serialization to dict, and easy integration with database and CSV import/export
    """
    
    def __init__(self, date: str, amount: float, description: str, category: str = "Other"):
        """
        Initializing a Transaction Object.
        
        Args:
            date (str): Date in format 'YYYY-MM-DD' (e.g., "2026-03-28")
            amount (float): Positive amount spent (e.g., PHP450.50)
            description (str): Free-text description of the transaction
            category (str): Optional category (e.g., "Groceries", "Entertainment", etc.)
        """
        
        self.date = date
        self.amount = amount
        self.description = description
        self.category = category
        self.id = None #Auto assigned when saved to DB
        
        #Validate inputs immediately
        self.validate_inputs()
        
    def validate_inputs (self):
        #Validate all transaction fields upon initialization
        if not self.date:
            raise ValueError("Date cannot be empty.")
        if not isinstance(self.date, str) or len(self.date) != 10:
            raise ValueError("Date must be in 'YYYY-MM-DD' format (exactly 10 characters).")
        if self.amount <= 0:
            raise ValueError("Amount must be a positive number (greater than 0).")
        if not isinstance(self.amount, (int, float)):
            raise ValueError("Amount must be a number (int, float).")
        if not isinstance(self.description, str):
            raise ValueError("Description must be a string.")
        if not isinstance(self.category, str):
            raise ValueError("Category must be a string.")
        
    def to_dict(self) -> dict:
        """
        Convert transaction object to a dictionary for use in:
        - JSON export
        - CSV writing
        - API responses
        - AI model input

        Returns:
            dict: Transaction as a dictionary
        """
        
        return {
            "id": self.id,
            "date": self.date,
            "amount": self.amount,
            "description": self.description,
            "category": self.category
        }
        
    def to_csv_row(self) -> list:
        """
        Convert transaction to list for easy CSV row generation.
        
        Returns:
            list: [date, amount, description, category]
        """
        
        return [
            self.date,
            self.amount,
            self.description,
            self.category
        ]
        
    def __repr__(self) -> str:
        #String representation for debugging.
        return f"Transaction({self.date}, ${self.amount:.2f}, '{self.description}', '{self.category}')"
    
    def __eq__(self, other) -> bool:
        """
        Allow comparison by date and amount (for deduplication).
        """
        if not isinstance(other, Transaction):
            return False
        return (self.date == other.date and abs(self.amount - other.amount) < 1e-6 and self.description.lower() == other.description.lower())
    
    def __hash__(self) -> int:
        """
        Make it hashable for use in sets (e.g., deduplication)
        """
        return hash((self.date, self.amount, self.description.lower()))