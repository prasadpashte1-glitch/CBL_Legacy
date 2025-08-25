from unittest.mock import patch
from decimal import Decimal
from reapp_python_project.operations import Operations, operations, _operations_instance


class TestOperations:
    def setup_method(self):
        """Reset the operations instance before each test."""
        self.ops = Operations()

    def test_init(self):
        """Test Operations initialization."""
        ops = Operations()
        assert ops.operation_type == ""
        assert ops.amount == Decimal("0.00")
        assert ops.final_balance == Decimal("1000.00")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    def test_execute_total_operation(self, mock_print, mock_data_program):
        """Test execute with TOTAL operation."""
        mock_data_program.return_value = Decimal("1500.00")

        self.ops.execute("TOTAL")

        assert self.ops.operation_type == "TOTAL "
        mock_data_program.assert_called_once_with("READ", Decimal("1000.00"))
        mock_print.assert_called_once_with("Current balance: 1500.00")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="250.50")
    def test_execute_credit_operation_success(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test execute with CREDIT operation - successful credit."""
        mock_data_program.side_effect = [Decimal("1000.00"), Decimal("1250.50")]

        self.ops.execute("CREDIT")

        assert self.ops.operation_type == "CREDIT"
        assert self.ops.amount == Decimal("250.50")
        assert mock_data_program.call_count == 2
        mock_data_program.assert_any_call("read", Decimal("1000.00"))
        mock_data_program.assert_any_call("write", Decimal("1250.50"))
        mock_print.assert_any_call("Enter credit amount: ")
        mock_print.assert_any_call("Amount credited. New balance: 1250.50")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="invalid")
    def test_execute_credit_operation_invalid_input(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test execute with CREDIT operation - invalid input."""
        self.ops.execute("CREDIT")

        mock_print.assert_any_call("Enter credit amount: ")
        mock_print.assert_any_call("Invalid amount entered.")
        mock_data_program.assert_not_called()

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="100.00")
    def test_execute_debit_operation_success(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test execute with DEBIT operation - successful debit."""
        mock_data_program.side_effect = [Decimal("1000.00"), Decimal("900.00")]

        self.ops.execute("DEBIT")

        assert self.ops.operation_type == "DEBIT "
        assert self.ops.amount == Decimal("100.00")
        assert mock_data_program.call_count == 2
        mock_data_program.assert_any_call("read", Decimal("1000.00"))
        mock_data_program.assert_any_call("write", Decimal("900.00"))
        mock_print.assert_any_call("Enter debit amount: ")
        mock_print.assert_any_call("Amount debited. New balance: 900.00")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="1500.00")
    def test_execute_debit_operation_insufficient_funds(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test execute with DEBIT operation - insufficient funds."""
        mock_data_program.return_value = Decimal("1000.00")

        self.ops.execute("DEBIT")

        assert self.ops.amount == Decimal("1500.00")
        mock_data_program.assert_called_once_with("read", Decimal("1000.00"))
        mock_print.assert_any_call("Enter debit amount: ")
        mock_print.assert_any_call("Insufficient funds for this debit.")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="invalid")
    def test_execute_debit_operation_invalid_input(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test execute with DEBIT operation - invalid input."""
        self.ops.execute("DEBIT")

        mock_print.assert_any_call("Enter debit amount: ")
        mock_print.assert_any_call("Invalid amount entered.")
        mock_data_program.assert_not_called()

    def test_execute_unknown_operation(self):
        """Test execute with unknown operation type."""
        self.ops.execute("UNKNOWN")

        assert self.ops.operation_type == "UNKNOW"  # Truncated to 6 chars

    @patch("builtins.input", return_value="100.00")
    @patch("builtins.print")
    @patch("reapp_python_project.operations.data_program")
    def test_operation_type_formatting(self, mock_data_program, mock_print, mock_input):
        """Test operation type formatting with padding and truncation."""
        mock_data_program.return_value = Decimal("1000.00")

        self.ops.execute("total")
        assert self.ops.operation_type == "TOTAL "

        self.ops.execute("credit")
        assert self.ops.operation_type == "CREDIT"

        self.ops.execute("debit")
        assert self.ops.operation_type == "DEBIT "

        self.ops.execute("verylongoperationname")
        assert self.ops.operation_type == "VERYLO"  # Truncated to 6 chars

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    def test_handle_total_operation(self, mock_print, mock_data_program):
        """Test _handle_total_operation method directly."""
        mock_data_program.return_value = Decimal("2000.00")

        self.ops._handle_total_operation()

        assert self.ops.final_balance == Decimal("2000.00")
        mock_data_program.assert_called_once_with("READ", Decimal("1000.00"))
        mock_print.assert_called_once_with("Current balance: 2000.00")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="  500.25  ")
    def test_handle_credit_operation_with_whitespace(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test _handle_credit_operation with whitespace in input."""
        mock_data_program.side_effect = [Decimal("1000.00"), Decimal("1500.25")]

        self.ops._handle_credit_operation()

        assert self.ops.amount == Decimal("500.25")
        mock_print.assert_any_call("Amount credited. New balance: 1500.25")

    @patch("reapp_python_project.operations.data_program")
    @patch("builtins.print")
    @patch("builtins.input", return_value="50.00")
    def test_handle_debit_operation_exact_balance(
        self, mock_input, mock_print, mock_data_program
    ):
        """Test _handle_debit_operation with exact balance amount."""
        mock_data_program.side_effect = [Decimal("50.00"), Decimal("0.00")]

        self.ops._handle_debit_operation()

        assert self.ops.amount == Decimal("50.00")
        assert self.ops.final_balance == Decimal("0.00")
        mock_print.assert_any_call("Amount debited. New balance: 0.00")


class TestOperationsFunction:
    @patch.object(_operations_instance, "execute")
    def test_operations_function(self, mock_execute):
        """Test the operations function calls the global instance."""
        operations("TOTAL")

        mock_execute.assert_called_once_with("TOTAL")

    @patch.object(_operations_instance, "execute")
    def test_operations_function_with_different_operations(self, mock_execute):
        """Test operations function with different operation types."""
        operations("CREDIT")
        mock_execute.assert_called_with("CREDIT")

        operations("DEBIT")
        mock_execute.assert_called_with("DEBIT")

        assert mock_execute.call_count == 2
