"""Centralized logging configuration for the application."""

import logging
import sys

from app.core.config import get_settings


def configure_logging() -> None:
    """Configure root logger with a consistent format.

    Called once at application startup (see app.main).
    """
    settings = get_settings()

    log_format = (
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    )

    logging.basicConfig(
        level=settings.log_level.upper(),
        format=log_format,
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def get_logger(name: str) -> logging.Logger:
    """Return a module-scoped logger.

    Args:
        name: Typically __name__ of the calling module.
    """
    return logging.getLogger(name)