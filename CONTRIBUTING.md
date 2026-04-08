# Contributing to agentium-py

Thank you for your interest in contributing to the Agentium Python SDK.

## Development Setup

1. Clone the repository:

```bash
git clone https://github.com/agentiumlabs/agentium-py.git
cd agentium-py
```

2. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Linting and Formatting

```bash
ruff check src/ tests/
ruff format src/ tests/
```

## Type Checking

```bash
mypy src/agentium/
```

## Code Style

- We use **ruff** for linting and formatting
- All public methods must have docstrings with examples
- Use type annotations everywhere
- Follow the patterns established by the Stripe and OpenAI Python SDKs

## Pull Requests

1. Fork the repository and create a feature branch
2. Make your changes with tests
3. Ensure `pytest`, `ruff check`, and `mypy` all pass
4. Submit a pull request with a clear description of the changes

## Reporting Issues

Open an issue on [GitHub](https://github.com/agentiumlabs/agentium-py/issues) with:

- A clear description of the problem
- Steps to reproduce
- Python version and SDK version
- Full error traceback if applicable
