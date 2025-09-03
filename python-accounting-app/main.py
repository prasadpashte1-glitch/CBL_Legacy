"""
MainProgram - Python equivalent of main.cob
Main entry point for the Account Management System
"""

from operations import call_operations

class MainProgram:
    """
    Equivalent to COBOL MainProgram
    Handles main menu logic and user interaction
    """
    
    def __init__(self):
        # Equivalent to WORKING-STORAGE SECTION
        # 01 USER-CHOICE PIC 9 VALUE 0
        # 01 CONTINUE-FLAG PIC X(3) VALUE 'YES'
        self.user_choice = 0
        self.continue_flag = 'YES'
    
    def run(self):
        """
        Equivalent to MAIN-LOGIC paragraph
        Main program loop
        """
        # Equivalent to: PERFORM UNTIL CONTINUE-FLAG = 'NO'
        while self.continue_flag == 'YES':
            self._display_menu()
            self._get_user_choice()
            self._process_choice()
        
        # Equivalent to: DISPLAY "Exiting the program. Goodbye!"
        print("Exiting the program. Goodbye!")
    
    def _display_menu(self):
        """
        Displays the main menu
        Equivalent to the DISPLAY statements in COBOL
        """
        print("--------------------------------")
        print("Account Management System")
        print("1. View Balance")
        print("2. Credit Account")
        print("3. Debit Account")
        print("4. Exit")
        print("--------------------------------")
        print("Enter your choice (1-4): ", end="")
    
    def _get_user_choice(self):
        """
        Gets user input for menu choice
        Equivalent to: ACCEPT USER-CHOICE
        """
        try:
            self.user_choice = int(input())
        except ValueError:
            self.user_choice = 0  # Invalid input, will be handled in _process_choice
    
    def _process_choice(self):
        """
        Processes user choice
        Equivalent to EVALUATE USER-CHOICE statement
        """
        if self.user_choice == 1:
            # Equivalent to: CALL 'Operations' USING 'TOTAL '
            call_operations('TOTAL ')
        elif self.user_choice == 2:
            # Equivalent to: CALL 'Operations' USING 'CREDIT'
            call_operations('CREDIT')
        elif self.user_choice == 3:
            # Equivalent to: CALL 'Operations' USING 'DEBIT '
            call_operations('DEBIT ')
        elif self.user_choice == 4:
            # Equivalent to: MOVE 'NO' TO CONTINUE-FLAG
            self.continue_flag = 'NO'
        else:
            # Equivalent to: WHEN OTHER
            print("Invalid choice, please select 1-4.")


def main():
    """
    Entry point function
    Equivalent to starting the COBOL program
    """
    # Create and run the main program
    main_program = MainProgram()
    main_program.run()


if __name__ == "__main__":
    main()
