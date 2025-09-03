"""
Validation module for financial transactions
Implements input validation for credit and debit amounts
"""

class TransactionValidationError(Exception):
    """Custom exception for transaction validation errors"""
    pass

def validate_transaction_amount(amount_str):
    """
    Validates transaction amount input
    
    Args:
        amount_str (str): Amount input as string
        
    Returns:
        float: Validated positive amount
        
    Raises:
        TransactionValidationError: If amount is invalid
    """
    try:
        # Convert to float
        amount = float(amount_str.strip())
        
        # Check if amount is positive
        if amount <= 0:
            raise TransactionValidationError(
                f"Transaction amount must be greater than zero. Entered: {amount}"
            )
        
        return amount
        
    except ValueError as e:
        raise TransactionValidationError(
            f"Invalid amount format. Please enter a valid positive number. Error: {str(e)}"
        )

def validate_positive_number(value):
    """
    Validates that a numeric value is positive
    
    Args:
        value (float): Numeric value to validate
        
    Returns:
        bool: True if positive, False otherwise
    """
    return isinstance(value, (int, float)) and value > 0

def format_error_message(error_type, amount=None):
    """
    Formats error messages for validation failures
    
    Args:
        error_type (str): Type of error ('negative', 'zero', 'invalid_format')
        amount (str, optional): The invalid amount entered
        
    Returns:
        str: Formatted error message
    """
    error_messages = {
        'negative': f"Error: Negative amounts are not allowed. Please enter a positive amount. Entered: {amount}",
        'zero': "Error: Zero amount is not allowed. Please enter a positive amount greater than zero.",
        'invalid_format': f"Error: Invalid number format. Please enter a valid positive number. Entered: {amount}",
        'empty': "Error: No amount entered. Please enter a positive amount."
    }
    
    return error_messages.get(error_type, f"Error: Invalid amount. Entered: {amount}")
