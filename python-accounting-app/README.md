# Python Account Management System

This is a Python translation of the COBOL Account Management System. The application maintains the same business logic and structure as the original COBOL implementation.

## File Structure

- **main.py** - Main program entry point (equivalent to main.cob)
- **operations.py** - Account operations handler (equivalent to operations.cob)  
- **data.py** - Data storage manager (equivalent to data.cob)
- **test_system.py** - Comprehensive test suite covering all TESTPLAN.md test cases
- **test_report_generator.py** - Generates detailed test execution reports
- **demo.py** - Interactive demonstration of the application
- **run_all_tests.py** - Comprehensive test runner for all validation

## Features

- View current account balance
- Credit money to account
- Debit money from account (with insufficient funds checking)
- Persistent balance storage within session
- Input validation and error handling
- Complete test coverage of business logic

## How to Run

### Start the Application
```bash
python3 main.py
```

### Run Tests
```bash
# Run basic test suite
python3 test_system.py

# Run with pytest framework
python3 -m pytest test_system.py -v

# Run comprehensive test suite
python3 run_all_tests.py

# Generate test execution report
python3 test_report_generator.py
```

### Run Demo
```bash
python3 demo.py
```

## Testing

This application includes comprehensive testing based on the original TESTPLAN.md:

### Test Cases Implemented
- **TC-1.1**: View Current Balance
- **TC-2.1**: Credit Account with Valid Amount  
- **TC-2.2**: Credit Account with Zero Amount
- **TC-3.1**: Debit Account with Valid Amount
- **TC-3.2**: Debit Account with Amount Greater Than Balance
- **TC-3.3**: Debit Account with Zero Amount
- **TC-4.1**: Exit the Application

### Additional Tests
- Menu display functionality
- Invalid menu choice handling
- Invalid input handling for amounts
- Data storage operations
- Complete workflow sequences

### Test Reports
The system generates detailed test execution reports in Markdown format, showing:
- Test case execution results
- Expected vs actual results
- Pass/fail status
- Execution statistics

## Architecture

The Python implementation follows the same modular structure as the COBOL version:

1. **MainProgram** (`main.py`) - Handles user interface and menu logic
2. **Operations** (`operations.py`) - Processes account operations based on operation type
3. **DataProgram** (`data.py`) - Manages balance data storage and retrieval

## Business Logic Preserved

- Initial balance: $1000.00
- Credit operations add to balance
- Debit operations subtract from balance only if sufficient funds exist
- Balance persistence maintained throughout session
- Input validation for menu choices and amounts
- Exact error messages matching COBOL behavior

## Key Differences from COBOL

- Object-oriented design with classes
- Exception handling for invalid inputs
- Python-native data types (float for decimal numbers)
- Modular imports instead of COBOL CALL statements
- Comprehensive unit testing framework

## Dependencies

- **Runtime**: Python 3.12+ (no external dependencies)
- **Testing**: pytest (for test framework support)

## Installation

```bash
# Install testing dependencies (optional)
pip install -r requirements.txt
```

## Validation

The application has been thoroughly tested and validated:
- ✅ 100% test coverage of TESTPLAN.md test cases
- ✅ All business logic matches COBOL implementation
- ✅ Error handling consistent with original behavior
- ✅ Input validation working correctly
- ✅ Data persistence functioning properly

This implementation serves as a solid foundation for further modernization efforts and can be used to validate business requirements with stakeholders.

## Test Configuration and Execution

### 1. Test Types and Organization

- **Unit Tests** : Testent les fonctions et classes isolément (ex : validation, opérations unitaires)
- **Integration Tests** : Vérifient l’interaction entre plusieurs modules (ex : workflow complet, persistance)
- **Edge Case Tests** : Ciblent les cas limites (valeurs extrêmes, entrées invalides, etc.)
- **Error Handling Tests** : Vérifient la robustesse face aux erreurs et exceptions

**Structure des tests** :
```
tests/
├── test_data.py         # Data layer unit/integration/edge/error tests
├── test_operations.py   # Operations layer comprehensive tests
├── test_main.py         # Main program flow and UI tests
└── test_integration.py  # Full workflow integration tests
```

**Conventions de nommage** :
- Fichiers : `test_*.py`
- Classes : `Test*`
- Fonctions : `test_[UnitOfWork]_[StateUnderTest]_[ExpectedBehavior]`
- Exemples :
  - `test_HandleCredit_ValidAmount_CreditsAccount`
  - `test_HandleDebit_InsufficientFunds_DisplaysErrorMessage`

### 2. Test Coverage and Scope

- **100% de couverture** sur tous les modules métier (`main.py`, `operations.py`, `data.py`, `validation.py`)
- **Rapport HTML** généré dans `htmlcov/` (ouvrir `htmlcov/index.html` dans un navigateur)
- **Fichiers de configuration** :
  - `.coveragerc` : exclusions et options coverage
  - `pytest.ini` : configuration de découverte et d’options pytest

### 3. Test Dependencies and Requirements

- **Python 3.12+**
- **pytest** (installé via `pip install -r requirements.txt`)
- **Aucune dépendance externe** pour l’application métier

### 4. Test Execution Instructions

#### a. Exécution rapide
```bash
python3 -m pytest
```

#### b. Exécution détaillée avec couverture
```bash
python3 -m pytest --cov=. --cov-report=term-missing --cov-report=html
```

#### c. Exemples de sorties attendues
```
==================== tests coverage ====================
Name            Stmts   Miss  Cover   Missing
---------------------------------------------
data.py            15      0   100%
main.py            38      0   100%
operations.py      53      0   100%
validation.py      15      0   100%
---------------------------------------------
TOTAL             121      0   100%
132 passed in 0.34s
```
