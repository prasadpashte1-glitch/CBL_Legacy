from typing import Optional
from reapp_python_project.operations import operations

class MainProgram:
    """Main program for the Account Management System.
    
    Provides a menu-driven interface for banking operations including
    balance inquiry, credit, debit, and exit functionality.
    """
    
    def __init__(self) -> None:
        self.user_choice: int = 0
        self.continue_flag: str = 'YES'
    
    def run(self) -> None:
        """Main program loop that displays menu and processes user choices."""
        while self.continue_flag == 'YES':
            self._display_menu()
            self._get_user_choice()
            self._process_choice()
        
        print("Exiting the program. Goodbye!")
    
    def _display_menu(self) -> None:
        """Display the main menu options."""
        print("--------------------------------")
        print("Account Management System")
        print("1. View Balance")
        print("2. Credit Account")
        print("3. Debit Account")
        print("4. Exit")
        print("--------------------------------")
        print("Enter your choice (1-4): ", end="")
    
    def _get_user_choice(self) -> None:
        """Accept user input for menu choice with error handling."""
        try:
            choice_input = input().strip()
            self.user_choice = int(choice_input)
        except (ValueError, TypeError):
            self.user_choice = 0  # Invalid input defaults to 0
    
    def _process_choice(self) -> None:
        """Process the user's menu choice using COBOL-style EVALUATE logic."""
        if self.user_choice == 1:
            # Call Operations with 'TOTAL ' (6 characters to match COBOL)
            operations('TOTAL ')
        elif self.user_choice == 2:
            # Call Operations with 'CREDIT' (6 characters to match COBOL)
            operations('CREDIT')
        elif self.user_choice == 3:
            # Call Operations with 'DEBIT ' (6 characters to match COBOL)
            operations('DEBIT ')
        elif self.user_choice == 4:
            # Set continue flag to 'NO' to exit the loop
            self.continue_flag = 'NO'
        else:
            # Handle invalid choices (WHEN OTHER equivalent)
            print("Invalid choice, please select 1-4.")

def main() -> None:
    """Entry point for the main program."""
    main_program = MainProgram()
    main_program.run()

if __name__ == "__main__":
    main()