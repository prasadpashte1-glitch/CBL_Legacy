from unittest.mock import patch, call
from main import MainProgram, main


class TestMainProgramMenuProcessing:
    """Test menu choice processing behavior"""
    
    def setup_method(self):
        """Reset state before each test"""
        self.main_program = MainProgram()
        
    @patch('main.call_operations')
    def test_process_choice_one_calls_operations_with_total(self, mock_operations):
        """Should call operations with TOTAL when choice is 1"""
        # Arrange
        self.main_program.user_choice = 1
        
        # Act
        self.main_program._process_choice()
        
        # Assert
        mock_operations.assert_called_once_with('TOTAL ')
        
    @patch('main.call_operations')
    def test_process_choice_two_calls_operations_with_credit(self, mock_operations):
        """Should call operations with CREDIT when choice is 2"""
        # Arrange
        self.main_program.user_choice = 2
        
        # Act
        self.main_program._process_choice()
        
        # Assert
        mock_operations.assert_called_once_with('CREDIT')
        
    @patch('main.call_operations')
    def test_process_choice_three_calls_operations_with_debit(self, mock_operations):
        """Should call operations with DEBIT when choice is 3"""
        # Arrange
        self.main_program.user_choice = 3
        
        # Act
        self.main_program._process_choice()
        
        # Assert
        mock_operations.assert_called_once_with('DEBIT ')
        
    def test_process_choice_four_sets_continue_flag_to_no(self):
        """Should set continue flag to NO when choice is 4"""
        # Arrange
        self.main_program.user_choice = 4
        
        # Act
        self.main_program._process_choice()
        
        # Assert
        assert self.main_program.continue_flag == 'NO'
        
    @patch('builtins.print')
    def test_process_choice_invalid_displays_error_message(self, mock_print):
        """Should display error message for invalid choice"""
        # Arrange
        self.main_program.user_choice = 9
        
        # Act
        self.main_program._process_choice()
        
        # Assert
        mock_print.assert_called_once_with("Invalid choice, please select 1-4.")


class TestMainProgramUserInput:
    """Test user input handling behavior"""
    
    def setup_method(self):
        """Reset state before each test"""
        self.main_program = MainProgram()
        
    @patch('builtins.input', return_value='2')
    def test_get_user_choice_with_valid_input_sets_choice_correctly(self, mock_input):
        """Should set user choice correctly for valid input"""
        # Act
        self.main_program._get_user_choice()
        
        # Assert
        assert self.main_program.user_choice == 2
        
    @patch('builtins.input', return_value='invalid')
    def test_get_user_choice_with_invalid_input_sets_choice_to_zero(self, mock_input):
        """Should set user choice to zero for invalid input"""
        # Act
        self.main_program._get_user_choice()
        
        # Assert
        assert self.main_program.user_choice == 0


class TestMainProgramWorkflow:
    """Test complete program workflow behavior"""
    
    def setup_method(self):
        """Reset state before each test"""
        self.main_program = MainProgram()
        
    @patch('builtins.print')
    @patch.object(MainProgram, '_get_user_choice')
    @patch.object(MainProgram, '_display_menu')
    @patch.object(MainProgram, '_process_choice')
    def test_run_executes_main_loop_until_exit_condition(self, mock_process, mock_display, mock_get_choice, mock_print):
        """Should execute main loop until continue flag is set to NO"""
        # Arrange
        call_count = 0
        def side_effect():
            nonlocal call_count
            call_count += 1
            if call_count >= 2:
                self.main_program.continue_flag = 'NO'
        mock_process.side_effect = side_effect
        
        # Act
        self.main_program.run()
        
        # Assert
        assert mock_display.call_count >= 2
        assert mock_get_choice.call_count >= 2
        assert mock_process.call_count >= 2
        mock_print.assert_called_with("Exiting the program. Goodbye!")


class TestMainFunction:
    """Test main function behavior"""
    
    @patch('builtins.print')
    @patch('builtins.input', return_value='4')  # Exit immediately
    def test_main_function_creates_and_runs_main_program_successfully(self, mock_input, mock_print):
        """Should create MainProgram instance and run it successfully"""
        # Act
        main()
        
        # Assert
        mock_print.assert_any_call("Exiting the program. Goodbye!")
