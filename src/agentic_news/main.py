"""
Main entry point for the Agentic News Aggregator application.
"""

import asyncio
import logging
from typing import Optional

from .utils.config import load_config
from .utils.logging import setup_logging


async def main() -> None:
    """
    Main application entry point.

    Initializes the orchestrator and starts the news aggregation process.
    """
    # Load configuration
    config = load_config()

    # Setup logging
    setup_logging(config.log_level)
    logger = logging.getLogger(__name__)

    logger.info("Starting Agentic News Aggregator")
    logger.info(f"Environment: {config.environment}")

    try:
        # TODO: Initialize orchestrator
        # TODO: Start agent coordination
        # TODO: Process news sources
        logger.info("News aggregation completed successfully")

    except Exception as e:
        logger.error(f"Application failed: {e}")
        raise


def cli_main() -> None:
    """
    CLI entry point that handles async execution.
    """
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    except Exception as e:
        print(f"Application failed: {e}")
        exit(1)


if __name__ == "__main__":
    cli_main()
