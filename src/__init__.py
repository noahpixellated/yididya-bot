#!/usr/bin/env python3
"""Brief description of what this script does."""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    """Main entry point of the script."""
    logger.info("Script started.")
    # Your code goes here


if __name__ == "__main__":
    main()
