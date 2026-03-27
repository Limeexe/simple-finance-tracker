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
        if 
    