# Re:App Python project (Re:App)

A project for the Re:App code refactor agent.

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