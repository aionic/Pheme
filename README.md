# Agentic News Aggregator

A sophisticated multi-agent news aggregation system built with Azure Agent Service, Semantic Kernel, and deployed on Azure Container Apps.

## 🎯 Project Overview

This system orchestrates multiple AI agents to gather, process, and analyze news from various sources (RSS, web scraping, APIs, GitHub repositories) using a cost-optimized, enterprise-grade architecture.

### Key Features
- **Multi-Agent Architecture**: Orchestrator with specialized worker agents
- **Azure Agent Service**: Auto function calling with guardrails
- **Cost-Optimized**: Consumption-based scaling with blob storage
- **Enterprise-Ready**: Comprehensive logging, monitoring, and best practices
- **Flexible Sources**: RSS feeds, web scraping (Playwright), APIs, GitHub repos
- **Model Diversity**: Strategic use of mini, full, thinking, and small language models

## 🏗️ Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Orchestrator  │───▶│  Worker Agents   │───▶│  Data Storage   │
│     Agent       │    │  - RSS Agent     │    │ - Raw Content   │
│                 │    │  - Web Scraper   │    │ - Processed     │
│                 │    │  - API Agent     │    │ - Trends (30d)  │
│                 │    │  - GitHub Agent  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│ Azure Functions │    │ Container Apps   │    │ Blob Storage    │
│ Timer Trigger   │    │ Semantic Kernel  │    │ Time-stamped    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## 📁 Project Structure

- **`/src`** - Core application code
- **`/agents`** - Agent definitions and personas
- **`/skills`** - MCP and custom skills
- **`/infra`** - Azure Bicep templates
- **`/docs`** - Documentation and ADRs
- **`/tests`** - Test suites
- **`/configs`** - Environment configurations

## 🚀 Quick Start

```bash
# Install UV (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone and setup project
git clone <your-repo-url>
cd agentic-news

# Create virtual environment and install dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate.fish  # Fish shell
# OR: source .venv/bin/activate  # Bash/Zsh

# Copy environment template and configure
cp .env.template .env
# Edit .env with your Azure credentials

# Generate requirements.txt for Azure deployment
uv export --format requirements-txt --no-hashes --output-file requirements.txt

# Run the application
uv run agentic-news

# Or run manually
uv run python -m agentic_news.main
```

## 📖 Documentation

- [Architecture Overview](docs/architecture/overview.md)
- [Agent Design](docs/agents/agent-design.md)
- [Deployment Guide](docs/deployment/azure-deployment.md)
- [Cost Optimization](docs/operations/cost-optimization.md)
- [Development Guide](docs/development/getting-started.md)

## 🔗 Quick Links

- [TODO List](TODO.md) - Planned features and improvements
- [CHANGELOG](CHANGELOG.md) - Version history
- [ADRs](docs/architecture/decisions/) - Architectural decisions
- [Session Log](SESSION.md) - Development session notes

## 🏷️ Tags
`azure` `semantic-kernel` `multi-agent` `news-aggregation` `python` `container-apps` `cost-optimization`
