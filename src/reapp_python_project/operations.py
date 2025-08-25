from typing import Optional
from decimal import Decimal
from reapp_python_project.data import data_program

class Operations:
    """Business logic operations for the banking system.
    
    Handles credit, debit, and balance inquiry operations with user interaction.
    """
    
    def __init__(self) -> None:
        self.operation_type: str = ""
        self.amount: Decimal = Decimal('0.00')
        self.final_balance: Decimal = Decimal('1000.00')
    
    def execute(self, passed_operation: str) -> None:
        """Execute banking operation based on the passed operation type.
        
        Args:
            passed_operation: Operation type ('TOTAL', 'CREDIT', or 'DEBIT')
        """
        # Move passed operation to operation type (mimicking COBOL MOVE)
        self.operation_type = passed_operation.upper().ljust(6)[:6]
        
        if self.operation_type == 'TOTAL ':
            self._handle_total_operation()
        elif self.operation_type == 'CREDIT':
            self._handle_credit_operation()
        elif self.operation_type == 'DEBIT ':
            self._handle_debit_operation()
    
    def _handle_total_operation(self) -> None:
        """Handle balance inquiry operation."""
        # Read current balance from data program
        self.final_balance = data_program('READ', self.final_balance)
        print(f"Current balance: {self.final_balance:.2f}")
    
    def _handle_credit_operation(self) -> None:
        """Handle credit (deposit) operation with user input."""
        print("Enter credit amount: ")
        try:
            amount_input = input().strip()
            self.amount = Decimal(amount_input)
            
            # Read current balance
            self.final_balance = data_program('read', self.final_balance)
            
            # Add credit amount to balance
            self.final_balance += self.amount
            
            # Write updated balance back to storage
            self.final_balance = data_program('write', self.final_balance)
            
            print(f"Amount credited. New balance: {self.final_balance:.2f}")
            
        except (ValueError, TypeError):
            print("Invalid amount entered.")
    
    def _handle_debit_operation(self) -> None:
        """Handle debit (withdrawal) operation with user input and balance validation."""
        print("Enter debit amount: ")
        try:
            amount_input = input().strip()
            self.amount = Decimal(amount_input)
            
            # Read current balance
            self.final_balance = data_program('read', self.final_balance)
            
            # Check if sufficient funds are available
            if self.final_balance >= self.amount:
                # Subtract debit amount from balance
                self.final_balance -= self.amount
                
                # Write updated balance back to storage
                self.final_balance = data_program('write', self.final_balance)
                
                print(f"Amount debited. New balance: {self.final_balance:.2f}")
            else:
                print("Insufficient funds for this debit.")
                
        except (ValueError, TypeError):
            print("Invalid amount entered.")

# Global instance to maintain state (mimics COBOL program behavior)
_operations_instance = Operations()

def operations(passed_operation: str) -> None:
    """Function interface to Operations for compatibility.
    
    Args:
        passed_operation: Operation type ('TOTAL', 'CREDIT', or 'DEBIT')
    """
    _operations_instance.execute(passed_operation)