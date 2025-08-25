from unittest.mock import patch, MagicMock
import pytest
from reapp_python_project.main import MainProgram, main


class TestMainProgram:
    
    def test_init(self):
        """Test MainProgram initialization."""
        program = MainProgram()
        assert program.user_choice == 0
        assert program.continue_flag == 'YES'
    
    @patch('builtins.print')
    def test_display_menu(self, mock_print):
        """Test menu display functionality."""
        program = MainProgram()
        program._display_menu()
        
        expected_calls = [
            "--------------------------------",
            "Account Management System",
            "1. View Balance",
            "2. Credit Account",
            "3. Debit Account",
            "4. Exit",
            "--------------------------------"
        ]
        
        # Check that print was called with expected messages
        for expected_call in expected_calls:
            mock_print.assert_any_call(expected_call)
        
        # Check the final print call with end parameter
        mock_print.assert_any_call("Enter your choice (1-4): ", end="")
    
    @patch('builtins.input', return_value='2')
    def test_get_user_choice_valid_input(self, mock_input):
        """Test getting valid user choice."""
        program = MainProgram()
        program._get_user_choice()
        assert program.user_choice == 2
    
    @patch('builtins.input', return_value='  3  ')
    def test_get_user_choice_with_whitespace(self, mock_input):
        """Test getting user choice with whitespace."""
        program = MainProgram()
        program._get_user_choice()
        assert program.user_choice == 3
    
    @patch('builtins.input', return_value='invalid')
    def test_get_user_choice_invalid_input(self, mock_input):
        """Test getting invalid user choice."""
        program = MainProgram()
        program._get_user_choice()
        assert program.user_choice == 0
    
    @patch('builtins.input', return_value='')
    def test_get_user_choice_empty_input(self, mock_input):
        """Test getting empty user choice."""
        program = MainProgram()
        program._get_user_choice()
        assert program.user_choice == 0
    
    @patch('builtins.input', side_effect=TypeError())
    def test_get_user_choice_type_error(self, mock_input):
        """Test handling TypeError in user choice input."""
        program = MainProgram()
        program._get_user_choice()
        assert program.user_choice == 0
    
    @patch('reapp_python_project.main.operations')
    def test_process_choice_view_balance(self, mock_operations):
        """Test processing choice 1 (View Balance)."""
        program = MainProgram()
        program.user_choice = 1
        program._process_choice()
        mock_operations.assert_called_once_with('TOTAL ')
    
    @patch('reapp_python_project.main.operations')
    def test_process_choice_credit_account(self, mock_operations):
        """Test processing choice 2 (Credit Account)."""
        program = MainProgram()
        program.user_choice = 2
        program._process_choice()
        mock_operations.assert_called_once_with('CREDIT')
    
    @patch('reapp_python_project.main.operations')
    def test_process_choice_debit_account(self, mock_operations):
        """Test processing choice 3 (Debit Account)."""
        program = MainProgram()
        program.user_choice = 3
        program._process_choice()
        mock_operations.assert_called_once_with('DEBIT ')
    
    def test_process_choice_exit(self):
        """Test processing choice 4 (Exit)."""
        program = MainProgram()
        program.user_choice = 4
        program._process_choice()
        assert program.continue_flag == 'NO'
    
    @patch('builtins.print')
    def test_process_choice_invalid(self, mock_print):
        """Test processing invalid choice."""
        program = MainProgram()
        program.user_choice = 5
        program._process_choice()
        mock_print.assert_called_once_with("Invalid choice, please select 1-4.")
    
    @patch('builtins.print')
    def test_process_choice_zero(self, mock_print):
        """Test processing choice 0 (invalid)."""
        program = MainProgram()
        program.user_choice = 0
        program._process_choice()
        mock_print.assert_called_once_with("Invalid choice, please select 1-4.")
    
    @patch('builtins.print')
    @patch('reapp_python_project.main.operations')
    @patch('builtins.input', side_effect=['1', '4'])
    def test_run_single_operation_then_exit(self, mock_input, mock_operations, mock_print):
        """Test running program with one operation then exit."""
        program = MainProgram()
        program.run()
        
        # Should call operations once for choice 1
        mock_operations.assert_called_with('TOTAL ')
        # Should print goodbye message
        mock_print.assert_any_call("Exiting the program. Goodbye!")
    
    @patch('builtins.print')
    @patch('builtins.input', return_value='4')
    def test_run_immediate_exit(self, mock_input, mock_print):
        """Test running program with immediate exit."""
        program = MainProgram()
        program.run()
        
        mock_print.assert_any_call("Exiting the program. Goodbye!")
    
    @patch('builtins.print')
    @patch('builtins.input', side_effect=['invalid', '2', '4'])
    @patch('reapp_python_project.main.operations')
    def test_run_with_invalid_then_valid_choice(self, mock_operations, mock_input, mock_print):
        """Test running program with invalid input followed by valid choices."""
        program = MainProgram()
        program.run()
        
        # Should handle invalid choice
        mock_print.assert_any_call("Invalid choice, please select 1-4.")
        # Should call operations for choice 2
        mock_operations.assert_called_with('CREDIT')
        # Should exit gracefully
        mock_print.assert_any_call("Exiting the program. Goodbye!")


class TestMainFunction:
    
    @patch.object(MainProgram, 'run')
    def test_main_function(self, mock_run):
        """Test main function creates and runs MainProgram."""
        main()
        mock_run.assert_called_once()
    
    @patch.object(MainProgram, 'run')
    @patch('reapp_python_project.main.MainProgram')
    def test_main_function_creates_instance(self, mock_main_program_class, mock_run):
        """Test main function creates MainProgram instance."""
        mock_instance = MagicMock()
        mock_main_program_class.return_value = mock_instance
        
        main()
        
        mock_main_program_class.assert_called_once()
        mock_instance.run.assert_called_once()