import pytest
from decimal import Decimal
from unittest.mock import patch
from reapp_python_project.data import DataProgram, data_program, _data_program_instance


class TestDataProgram:
    
    def test_init_sets_default_balance(self):
        """Test that DataProgram initializes with default balance of 1000.00"""
        program = DataProgram()
        assert program._storage_balance == Decimal('1000.00')
    
    def test_execute_read_operation(self):
        """Test READ operation returns current balance"""
        program = DataProgram()
        result = program.execute('READ')
        assert result == Decimal('1000.00')
    
    def test_execute_read_operation_case_insensitive(self):
        """Test READ operation works with different cases"""
        program = DataProgram()
        assert program.execute('read') == Decimal('1000.00')
        assert program.execute('Read') == Decimal('1000.00')
        assert program.execute('READ') == Decimal('1000.00')
    
    def test_execute_read_operation_with_whitespace(self):
        """Test READ operation handles whitespace"""
        program = DataProgram()
        assert program.execute(' READ ') == Decimal('1000.00')
        assert program.execute('\tread\n') == Decimal('1000.00')
    
    def test_execute_write_operation(self):
        """Test WRITE operation updates and returns balance"""
        program = DataProgram()
        new_balance = Decimal('500.50')
        result = program.execute('WRITE', new_balance)
        assert result == new_balance
        assert program._storage_balance == new_balance
    
    def test_execute_write_operation_case_insensitive(self):
        """Test WRITE operation works with different cases"""
        program = DataProgram()
        new_balance = Decimal('750.25')
        assert program.execute('write', new_balance) == new_balance
        assert program.execute('Write', Decimal('800.00')) == Decimal('800.00')
        assert program.execute('WRITE', Decimal('900.00')) == Decimal('900.00')
    
    def test_execute_write_operation_with_whitespace(self):
        """Test WRITE operation handles whitespace"""
        program = DataProgram()
        new_balance = Decimal('300.75')
        result = program.execute(' WRITE ', new_balance)
        assert result == new_balance
        assert program._storage_balance == new_balance
    
    def test_execute_write_operation_zero_balance(self):
        """Test WRITE operation with zero balance"""
        program = DataProgram()
        result = program.execute('WRITE', Decimal('0.00'))
        assert result == Decimal('0.00')
        assert program._storage_balance == Decimal('0.00')
    
    def test_execute_write_operation_negative_balance(self):
        """Test WRITE operation with negative balance"""
        program = DataProgram()
        negative_balance = Decimal('-100.50')
        result = program.execute('WRITE', negative_balance)
        assert result == negative_balance
        assert program._storage_balance == negative_balance
    
    def test_execute_unknown_operation(self):
        """Test unknown operation returns current balance without modification"""
        program = DataProgram()
        original_balance = program._storage_balance
        result = program.execute('UNKNOWN')
        assert result == original_balance
        assert program._storage_balance == original_balance
    
    def test_execute_empty_operation(self):
        """Test empty operation returns current balance"""
        program = DataProgram()
        original_balance = program._storage_balance
        result = program.execute('')
        assert result == original_balance
        assert program._storage_balance == original_balance
    
    def test_execute_read_after_write(self):
        """Test READ operation after WRITE returns updated balance"""
        program = DataProgram()
        new_balance = Decimal('2500.00')
        program.execute('WRITE', new_balance)
        read_result = program.execute('READ')
        assert read_result == new_balance
    
    def test_execute_multiple_writes(self):
        """Test multiple WRITE operations update balance correctly"""
        program = DataProgram()
        balances = [Decimal('100.00'), Decimal('200.00'), Decimal('300.00')]
        
        for balance in balances:
            result = program.execute('WRITE', balance)
            assert result == balance
            assert program._storage_balance == balance


class TestDataProgramFunction:
    
    @patch('reapp_python_project.data._data_program_instance')
    def test_data_program_calls_instance_execute(self, mock_instance):
        """Test that data_program function calls the global instance execute method"""
        mock_instance.execute.return_value = Decimal('1000.00')
        
        result = data_program('READ')
        
        mock_instance.execute.assert_called_once_with('READ', Decimal('0.00'))
        assert result == Decimal('1000.00')
    
    @patch('reapp_python_project.data._data_program_instance')
    def test_data_program_with_balance_parameter(self, mock_instance):
        """Test data_program function passes balance parameter correctly"""
        mock_instance.execute.return_value = Decimal('500.00')
        balance = Decimal('500.00')
        
        result = data_program('WRITE', balance)
        
        mock_instance.execute.assert_called_once_with('WRITE', balance)
        assert result == Decimal('500.00')
    
    @patch('reapp_python_project.data._data_program_instance')
    def test_data_program_default_balance_parameter(self, mock_instance):
        """Test data_program function uses default balance when not provided"""
        mock_instance.execute.return_value = Decimal('1000.00')
        
        data_program('READ')
        
        mock_instance.execute.assert_called_once_with('READ', Decimal('0.00'))


class TestGlobalInstance:
    
    def test_global_instance_exists(self):
        """Test that global instance is created"""
        assert _data_program_instance is not None
        assert isinstance(_data_program_instance, DataProgram)
    
    def test_global_instance_maintains_state(self):
        """Test that global instance maintains state across function calls"""
        # Reset to known state
        data_program('WRITE', Decimal('1000.00'))
        
        # Write a new balance
        new_balance = Decimal('555.55')
        data_program('WRITE', new_balance)
        
        # Read should return the updated balance
        result = data_program('READ')
        assert result == new_balance
    
    def test_global_instance_isolation_from_new_instances(self):
        """Test that global instance is separate from new DataProgram instances"""
        # Modify global instance
        data_program('WRITE', Decimal('777.77'))
        
        # Create new instance
        new_instance = DataProgram()
        
        # New instance should have default balance
        assert new_instance._storage_balance == Decimal('1000.00')
        
        # Global instance should maintain its modified state
        assert data_program('READ') == Decimal('777.77')