"""
Operations - Python equivalent of operations.cob
Handles account operations: view balance, credit, and debit
"""

from data import call_data_program
from validation import validate_transaction_amount, TransactionValidationError

class Operations:
    """
    Equivalent to COBOL Operations program
    Handles account operations based on operation type
    """
    
    def __init__(self):
        # Equivalent to WORKING-STORAGE SECTION
        # 01 OPERATION-TYPE PIC X(6)
        # 01 AMOUNT PIC 9(6)V99
        # 01 FINAL-BALANCE PIC 9(6)V99 VALUE 1000.00
        self.operation_type = ""
        self.amount = 0.0
        self.final_balance = 1000.0
    
    def execute(self, passed_operation):
        """
        Equivalent to PROCEDURE DIVISION USING PASSED-OPERATION
        
        Args:
            passed_operation (str): Operation type ('TOTAL', 'CREDIT', 'DEBIT')
        """
        # Equivalent to: MOVE PASSED-OPERATION TO OPERATION-TYPE
        self.operation_type = passed_operation.strip().upper()
        
        if self.operation_type == 'TOTAL':
            self._handle_total()
        elif self.operation_type == 'CREDIT':
            self._handle_credit()
        elif self.operation_type == 'DEBIT':
            self._handle_debit()
    
    def _handle_total(self):
        """
        Equivalent to TOTAL operation in COBOL
        Displays current balance
        """
        # Equivalent to: CALL 'DataProgram' USING 'READ', FINAL-BALANCE
        self.final_balance = call_data_program('READ')
        # Equivalent to: DISPLAY "Current balance: " FINAL-BALANCE
        print(f"Current balance: {self.final_balance:.2f}")
    
    def _handle_credit(self):
        """
        Equivalent to CREDIT operation in COBOL
        Credits amount to account with input validation
        """
        # Equivalent to: DISPLAY "Enter credit amount: "
        print("Enter credit amount: ")
        try:
            # Equivalent to: ACCEPT AMOUNT
            amount_input = input().strip()
            
            # Validate transaction amount (must be positive)
            self.amount = validate_transaction_amount(amount_input)
            
            # Equivalent to: CALL 'DataProgram' USING 'READ', FINAL-BALANCE
            self.final_balance = call_data_program('READ')
            
            # Equivalent to: ADD AMOUNT TO FINAL-BALANCE
            self.final_balance += self.amount
            
            # Equivalent to: CALL 'DataProgram' USING 'WRITE', FINAL-BALANCE
            call_data_program('WRITE', self.final_balance)
            
            # Equivalent to: DISPLAY "Amount credited. New balance: " FINAL-BALANCE
            print(f"Amount credited. New balance: {self.final_balance:.2f}")
            
        except TransactionValidationError as e:
            print(str(e))
        except ValueError:
            print("Invalid amount entered. Please enter a valid positive number.")
        except EOFError:
            print("Input cancelled. Credit operation aborted.")
    
    def _handle_debit(self):
        """
        Equivalent to DEBIT operation in COBOL
        Debits amount from account with insufficient funds check and input validation
        """
        # Equivalent to: DISPLAY "Enter debit amount: "
        print("Enter debit amount: ")
        try:
            # Equivalent to: ACCEPT AMOUNT
            amount_input = input().strip()
            
            # Validate transaction amount (must be positive)
            self.amount = validate_transaction_amount(amount_input)
            
            # Equivalent to: CALL 'DataProgram' USING 'read', FINAL-BALANCE
            self.final_balance = call_data_program('read')
            
            # Equivalent to: IF FINAL-BALANCE >= AMOUNT
            if self.final_balance >= self.amount:
                # Equivalent to: SUBTRACT AMOUNT FROM FINAL-BALANCE
                self.final_balance -= self.amount
                
                # Equivalent to: CALL 'DataProgram' USING 'WRITE', FINAL-BALANCE
                call_data_program('WRITE', self.final_balance)
                
                # Equivalent to: DISPLAY "Amount debited. New balance: " FINAL-BALANCE
                print(f"Amount debited. New balance: {self.final_balance:.2f}")
            else:
                # Equivalent to: DISPLAY "Insufficient funds for this debit."
                print("Insufficient funds for this debit.")
                
        except TransactionValidationError as e:
            print(str(e))
        except ValueError:
            print("Invalid amount entered. Please enter a valid positive number.")
        except EOFError:
            print("Input cancelled. Debit operation aborted.")


# Global instance to maintain state across calls
_operations_instance = Operations()

def call_operations(operation_type):
    """
    Function interface that mimics COBOL CALL 'Operations'
    
    Args:
        operation_type (str): Operation type ('TOTAL', 'CREDIT', 'DEBIT')
    """
    _operations_instance.execute(operation_type)
