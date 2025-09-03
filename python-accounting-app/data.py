"""
DataProgram - Python equivalent of data.cob
Handles data storage operations for account balance
"""

class DataProgram:
    """
    Equivalent to COBOL DataProgram
    Manages balance storage with read/write operations
    """
    
    def __init__(self):
        # Equivalent to WORKING-STORAGE SECTION
        # 01 STORAGE-BALANCE PIC 9(6)V99 VALUE 1000.00
        self._storage_balance = 1000.00
    
    def execute(self, operation_type, balance=None):
        """
        Equivalent to PROCEDURE DIVISION USING PASSED-OPERATION BALANCE
        
        Args:
            operation_type (str): 'READ' or 'WRITE'
            balance (float): Balance value for write operations
            
        Returns:
            float: Current balance for read operations, None for write operations
        """
        operation_type = operation_type.strip().upper()
        
        if operation_type == 'READ':
            # Equivalent to: MOVE STORAGE-BALANCE TO BALANCE
            return self._storage_balance
            
        elif operation_type == 'WRITE':
            # Equivalent to: MOVE BALANCE TO STORAGE-BALANCE
            if balance is not None:
                self._storage_balance = float(balance)
            return None
        
        return None


# Global instance to maintain state across calls (like COBOL working storage)
_data_program_instance = DataProgram()

def call_data_program(operation_type, balance=None):
    """
    Function interface that mimics COBOL CALL 'DataProgram'
    
    Args:
        operation_type (str): 'READ' or 'WRITE'
        balance (float): Balance value for write operations
        
    Returns:
        float: Current balance for read operations, None for write operations
    """
    return _data_program_instance.execute(operation_type, balance)
