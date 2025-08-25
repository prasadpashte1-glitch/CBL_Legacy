from typing import Tuple
from decimal import Decimal

class DataProgram:
    """Data management component for the banking system.
    
    Handles persistent storage of account balance with read/write operations.
    """
    
    def __init__(self) -> None:
        # Initialize storage balance to 1000.00 as per COBOL original
        self._storage_balance: Decimal = Decimal('1000.00')
    
    def execute(self, operation_type: str, balance: Decimal = Decimal('0.00')) -> Decimal:
        """Execute data operation based on operation type.
        
        Args:
            operation_type: Type of operation ('READ' or 'WRITE')
            balance: Balance value for write operations
            
        Returns:
            Current balance value
        """
        operation_type = operation_type.upper().strip()
        
        if operation_type == 'READ':
            # Return current stored balance
            return self._storage_balance
        elif operation_type == 'WRITE':
            # Update stored balance with provided value
            self._storage_balance = balance
            return self._storage_balance
        else:
            # Return current balance for unknown operations
            return self._storage_balance

# Global instance to maintain state across calls (mimics COBOL behavior)
_data_program_instance = DataProgram()

def data_program(operation_type: str, balance: Decimal = Decimal('0.00')) -> Decimal:
    """Function interface to DataProgram for compatibility.
    
    Args:
        operation_type: Type of operation ('READ' or 'WRITE')
        balance: Balance value for write operations
        
    Returns:
        Current balance value
    """
    return _data_program_instance.execute(operation_type, balance)