# Core Application Structure

## Main Modules

### `/src/agentic_news/orchestrator/`
- **`coordinator.py`** - Main orchestrator logic with Azure Agent Service
- **`planner.py`** - Task planning and strategy selection
- **`monitor.py`** - Cost and performance monitoring
- **`guardrails.py`** - Safety and budget enforcement

### `/src/agentic_news/agents/`
- **`base_agent.py`** - Abstract base class for all worker agents
- **`rss_agent.py`** - RSS feed processing agent
- **`web_agent.py`** - Web scraping agent (Playwright)
- **`api_agent.py`** - API integration agent
- **`github_agent.py`** - GitHub repository monitoring agent

### `/src/agentic_news/skills/`
- **`mcp_skills/`** - MCP server implementations
- **`core_skills/`** - Traditional Semantic Kernel skills
- **`custom_skills/`** - Project-specific skill implementations

### `/src/agentic_news/storage/`
- **`blob_manager.py`** - Azure Blob Storage operations
- **`timestamp_handler.py`** - Time-based data organization
- **`trend_analyzer.py`** - 30-day trend analysis

### `/src/agentic_news/models/`
- **`data_models.py`** - Pydantic models for data structures
- **`agent_models.py`** - Agent communication schemas
- **`storage_models.py`** - Storage and retrieval schemas

### `/src/agentic_news/utils/`
- **`config.py`** - Configuration management
- **`logging.py`** - Structured logging setup
- **`helpers.py`** - Common utility functions

## Entry Points

### `main.py`
Primary entry point for the application

### `function_app.py`
Azure Functions entry point for timer triggers

### `manual_trigger.py`
Script for manual execution during development

## Package Structure (UV Best Practices)

Using `agentic_news` package name (underscores) following Python naming conventions while the project uses hyphens (`agentic-news`) for the repository and distribution name.

---

*This structure follows modern Python packaging best practices with UV and pyproject.toml.*
