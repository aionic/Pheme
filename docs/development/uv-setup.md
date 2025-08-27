# UV Development Setup

## Quick Start with UV

### 1. Install UV
```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or via pip
pip install uv
```

### 2. Initialize Development Environment
```bash
# Create virtual environment and install dependencies
uv sync

# Activate virtual environment 
source .venv/bin/activate.fish  # Fish shell
# OR
source .venv/bin/activate       # Bash/Zsh
# OR
.venv\Scripts\activate          # Windows

# Install with development dependencies
uv sync --extra dev
```

### 3. Development Commands
```bash
# Add a new dependency
uv add package-name

# Add a development dependency
uv add --group dev package-name

# Update dependencies
uv lock --upgrade

# Export requirements.txt for Azure App Service
uv export --format requirements-txt --no-hashes --output-file requirements.txt

# Run the application
uv run python -m agentic_news.main

# Run tests
uv run pytest

# Format code
uv run black src/ tests/
uv run ruff check src/ tests/

# Type checking
uv run mypy src/
```

## Project Structure (UV Best Practices)

```
agentic-news/
├── pyproject.toml          # Project configuration and dependencies
├── uv.lock                 # Locked dependency versions
├── requirements.txt        # Generated for Azure compatibility
├── src/
│   └── agentic_news/       # Main package (using underscores)
│       ├── __init__.py
│       ├── main.py
│       ├── orchestrator/
│       ├── agents/
│       └── ...
├── tests/
├── docs/
└── ...
```

## Key Benefits of UV

1. **Speed**: 10-100x faster than pip
2. **Reliability**: Better dependency resolution
3. **Modern**: Native support for pyproject.toml
4. **Compatibility**: Works with existing pip workflows
5. **Lockfiles**: Reproducible environments with uv.lock

## Azure Deployment

For Azure App Service deployment:
```bash
# Generate requirements.txt before deployment
uv export --format requirements-txt --no-hashes --output-file requirements.txt
```

This maintains compatibility with Azure's build process while using UV for development.

## Environment Management

```bash
# Create project with specific Python version
uv init --python 3.11

# Show current environment info
uv info

# List installed packages
uv pip list

# Show dependency tree
uv tree
```
