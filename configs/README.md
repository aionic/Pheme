# Environment Configuration Files

## Development Environment (`dev.env`)
```env
# Azure Configuration
AZURE_SUBSCRIPTION_ID=your-dev-subscription-id
AZURE_RESOURCE_GROUP=rg-agentic-news-dev
AZURE_LOCATION=eastus2

# Storage Configuration
STORAGE_ACCOUNT_NAME=agnewsdevstg
RAW_CONTAINER_NAME=raw-content
PROCESSED_CONTAINER_NAME=processed-content
TRENDS_CONTAINER_NAME=trends-data

# AI Services
AZURE_OPENAI_ENDPOINT=https://your-dev-openai.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
THINKING_MODEL_DEPLOYMENT=gpt-4-thinking
FULL_MODEL_DEPLOYMENT=gpt-4
MINI_MODEL_DEPLOYMENT=gpt-4o-mini
EMBEDDING_MODEL_DEPLOYMENT=text-embedding-ada-002

# Cost Management
DAILY_BUDGET_LIMIT=5.00
TOKEN_BUDGET_LIMIT=5000
ALERT_THRESHOLD=0.8

# Monitoring
APPLICATION_INSIGHTS_CONNECTION_STRING=your-dev-insights-connection
LOG_LEVEL=DEBUG

# Agent Configuration
MAX_WORKER_AGENTS=4
ORCHESTRATOR_TIMEOUT=600
WORKER_TIMEOUT=300
```

## Production Environment (`prod.env`)
```env
# Azure Configuration
AZURE_SUBSCRIPTION_ID=your-prod-subscription-id
AZURE_RESOURCE_GROUP=rg-agentic-news-prod
AZURE_LOCATION=eastus2

# Storage Configuration
STORAGE_ACCOUNT_NAME=agnewsprodstg
RAW_CONTAINER_NAME=raw-content
PROCESSED_CONTAINER_NAME=processed-content
TRENDS_CONTAINER_NAME=trends-data

# AI Services
AZURE_OPENAI_ENDPOINT=https://your-prod-openai.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
THINKING_MODEL_DEPLOYMENT=gpt-4-thinking
FULL_MODEL_DEPLOYMENT=gpt-4
MINI_MODEL_DEPLOYMENT=gpt-4o-mini
EMBEDDING_MODEL_DEPLOYMENT=text-embedding-ada-002

# Cost Management
DAILY_BUDGET_LIMIT=10.00
TOKEN_BUDGET_LIMIT=10000
ALERT_THRESHOLD=0.8

# Monitoring
APPLICATION_INSIGHTS_CONNECTION_STRING=your-prod-insights-connection
LOG_LEVEL=INFO

# Agent Configuration
MAX_WORKER_AGENTS=6
ORCHESTRATOR_TIMEOUT=600
WORKER_TIMEOUT=300
```

## Configuration Templates
These files serve as templates. Actual values should be:
1. Stored in Azure Key Vault for production
2. Managed via azd environment variables
3. Never committed to source control

## Usage
```bash
# Development
azd env set --env dev

# Production  
azd env set --env prod
```
