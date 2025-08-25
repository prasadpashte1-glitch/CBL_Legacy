# Re:App Python project (Re:App)

A Python implementation of a COBOL account management system, refactored for the Re:App code refactor agent. This project demonstrates the conversion of legacy COBOL banking operations into modern Python code with comprehensive testing and type safety.

## Features

- Account balance management with persistent storage
- Credit and debit operations with validation
- Interactive command-line interface
- Comprehensive test coverage (51 tests)
- Type-safe implementation with mypy
- Clean code standards with ruff formatting

## Installation

```bash
uv sync
```

## Usage

```bash
uv run reapp-python-project
```

## Development

Run the tests:
```bash
uv run pytest
```

Run the linter:
```bash
uv run ruff format
uv run ruff check --fix
```

Run the type checker:
```bash
uv run mypy src
```

Run the dependency checker:
```bash
uv run deptry src
```

## Project Status

- ✅ All linting checks passed (9 files)
- ✅ Type checking passed (4 source files)
- ✅ All tests passing (51 tests total)
  - 19 data module tests
  - 14 operations module tests
  - 18 main module tests