import pytest
from validation import validate_transaction_amount, TransactionValidationError


class TestTransactionValidation:
    """Test transaction amount validation behavior"""
    
    def test_valid_positive_amount_returns_converted_float(self):
        """Should convert and return valid positive amount as float"""
        # Arrange
        amount_str = "150.75"
        
        # Act
        result = validate_transaction_amount(amount_str)
        
        # Assert
        assert result == 150.75
        assert isinstance(result, float)
        
    def test_valid_integer_amount_returns_converted_float(self):
        """Should convert and return valid integer amount as float"""
        # Arrange
        amount_str = "100"
        
        # Act
        result = validate_transaction_amount(amount_str)
        
        # Assert
        assert result == 100.0
        assert isinstance(result, float)
        
    def test_zero_amount_raises_validation_error_with_message(self):
        """Should raise TransactionValidationError for zero amount"""
        # Act & Assert
        with pytest.raises(TransactionValidationError) as exc_info:
            validate_transaction_amount("0")
        assert "must be greater than zero" in str(exc_info.value)
        
    def test_negative_amount_raises_validation_error_with_message(self):
        """Should raise TransactionValidationError for negative amount"""
        # Act & Assert
        with pytest.raises(TransactionValidationError) as exc_info:
            validate_transaction_amount("-25.50")
        assert "must be greater than zero" in str(exc_info.value)
        
    def test_invalid_format_raises_validation_error_with_message(self):
        """Should raise TransactionValidationError for invalid format"""
        # Act & Assert
        with pytest.raises(TransactionValidationError) as exc_info:
            validate_transaction_amount("abc")
        assert "Invalid amount format" in str(exc_info.value)
        
    def test_empty_string_raises_validation_error_with_message(self):
        """Should raise TransactionValidationError for empty input"""
        # Act & Assert
        with pytest.raises(TransactionValidationError) as exc_info:
            validate_transaction_amount("")
        assert "Invalid amount format" in str(exc_info.value)
        
    def test_whitespace_only_raises_validation_error_with_message(self):
        """Should raise TransactionValidationError for whitespace-only input"""
        # Act & Assert
        with pytest.raises(TransactionValidationError) as exc_info:
            validate_transaction_amount("   ")
        assert "Invalid amount format" in str(exc_info.value)


class TestTransactionValidationError:
    """Test custom exception behavior"""
    
    def test_exception_stores_and_returns_error_message(self):
        """Should store and return the provided error message"""
        # Arrange
        error_message = "Test validation error message"
        
        # Act
        error = TransactionValidationError(error_message)
        
        # Assert
        assert str(error) == error_message
        assert isinstance(error, Exception)
