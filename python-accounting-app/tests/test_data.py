from data import DataProgram, call_data_program, _data_program_instance


class TestDataProgram:
    """Test core data program functionality"""
    
    def test_execute_write_updates_storage(self):
        """Should update storage balance for WRITE operations"""
        # Arrange
        data_program = DataProgram()
        
        # Act
        result = data_program.execute('WRITE', 1500.75)
        
        # Assert
        assert result is None
        assert data_program._storage_balance == 1500.75
        
    def test_execute_unknown_operation_returns_none(self):
        """Should return None for unknown operations"""
        # Arrange
        data_program = DataProgram()
        
        # Act
        result = data_program.execute('UNKNOWN')
        
        # Assert
        assert result is None


class TestCallDataProgram:
    """Test global data program interface"""
    
    def test_call_data_program_delegates_to_instance(self):
        """Should delegate calls to global data program instance"""
        # Act
        result = call_data_program('READ')
        
        # Assert
        assert isinstance(result, float)
