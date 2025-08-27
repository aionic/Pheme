"""
Configuration management for the Agentic News Aggregator.
"""

import os
from dataclasses import dataclass
from typing import List, Optional

from dotenv import load_dotenv


@dataclass
class AgentConfig:
    """Configuration for agent behavior."""

    max_worker_agents: int
    orchestrator_timeout: int
    worker_timeout: int


@dataclass
class AzureConfig:
    """Azure service configuration."""

    subscription_id: str
    resource_group: str
    location: str

    # Storage
    storage_account_name: str
    raw_container_name: str
    processed_container_name: str
    trends_container_name: str

    # AI Services
    openai_endpoint: str
    openai_api_version: str
    thinking_model_deployment: str
    full_model_deployment: str
    mini_model_deployment: str
    embedding_model_deployment: str

    # Monitoring
    application_insights_connection_string: str


@dataclass
class CostConfig:
    """Cost management configuration."""

    daily_budget_limit: float
    token_budget_limit: int
    alert_threshold: float


@dataclass
class NewsSourcesConfig:
    """News sources configuration."""

    rss_feeds: List[str]
    web_scrape_urls: List[str]
    api_endpoints: List[str]
    github_repos: List[str]


@dataclass
class AppConfig:
    """Main application configuration."""

    environment: str
    log_level: str
    azure: AzureConfig
    agent: AgentConfig
    cost: CostConfig
    sources: NewsSourcesConfig


def load_config() -> AppConfig:
    """
    Load configuration from environment variables and .env file.

    Returns:
        AppConfig: The loaded configuration

    Raises:
        ValueError: If required configuration is missing
    """
    # Load environment variables from .env file
    load_dotenv()

    # Helper function to get required env var
    def get_required_env(key: str) -> str:
        value = os.getenv(key)
        if not value:
            raise ValueError(f"Required environment variable {key} is not set")
        return value

    # Helper function to get optional env var with default
    def get_optional_env(key: str, default: str) -> str:
        return os.getenv(key, default)

    # Helper function to parse list from env var
    def parse_list_env(key: str) -> List[str]:
        value = os.getenv(key, "")
        return [item.strip() for item in value.split(",") if item.strip()]

    # Build configuration
    azure_config = AzureConfig(
        subscription_id=get_required_env("AZURE_SUBSCRIPTION_ID"),
        resource_group=get_required_env("AZURE_RESOURCE_GROUP"),
        location=get_optional_env("AZURE_LOCATION", "eastus2"),
        storage_account_name=get_required_env("STORAGE_ACCOUNT_NAME"),
        raw_container_name=get_optional_env("RAW_CONTAINER_NAME", "raw-content"),
        processed_container_name=get_optional_env(
            "PROCESSED_CONTAINER_NAME", "processed-content"
        ),
        trends_container_name=get_optional_env("TRENDS_CONTAINER_NAME", "trends-data"),
        openai_endpoint=get_required_env("AZURE_OPENAI_ENDPOINT"),
        openai_api_version=get_optional_env("AZURE_OPENAI_API_VERSION", "2024-02-01"),
        thinking_model_deployment=get_required_env("THINKING_MODEL_DEPLOYMENT"),
        full_model_deployment=get_required_env("FULL_MODEL_DEPLOYMENT"),
        mini_model_deployment=get_required_env("MINI_MODEL_DEPLOYMENT"),
        embedding_model_deployment=get_required_env("EMBEDDING_MODEL_DEPLOYMENT"),
        application_insights_connection_string=get_required_env(
            "APPLICATION_INSIGHTS_CONNECTION_STRING"
        ),
    )

    agent_config = AgentConfig(
        max_worker_agents=int(get_optional_env("MAX_WORKER_AGENTS", "4")),
        orchestrator_timeout=int(get_optional_env("ORCHESTRATOR_TIMEOUT", "600")),
        worker_timeout=int(get_optional_env("WORKER_TIMEOUT", "300")),
    )

    cost_config = CostConfig(
        daily_budget_limit=float(get_optional_env("DAILY_BUDGET_LIMIT", "5.00")),
        token_budget_limit=int(get_optional_env("TOKEN_BUDGET_LIMIT", "5000")),
        alert_threshold=float(get_optional_env("ALERT_THRESHOLD", "0.8")),
    )

    sources_config = NewsSourcesConfig(
        rss_feeds=parse_list_env("RSS_FEEDS"),
        web_scrape_urls=parse_list_env("WEB_SCRAPE_URLS"),
        api_endpoints=parse_list_env("API_ENDPOINTS"),
        github_repos=parse_list_env("GITHUB_REPOS"),
    )

    return AppConfig(
        environment=get_optional_env("ENVIRONMENT", "development"),
        log_level=get_optional_env("LOG_LEVEL", "INFO"),
        azure=azure_config,
        agent=agent_config,
        cost=cost_config,
        sources=sources_config,
    )
