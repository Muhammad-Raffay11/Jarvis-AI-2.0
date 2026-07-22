"""
logger.py
Professional logging system for Jarvis AI Assistant v2.0
"""

import logging
from logging.handlers import RotatingFileHandler

from config.paths import LOG_FILE
from config.constants import APP_NAME

# Configure logger
logger = logging.getLogger(APP_NAME)
logger.setLevel(logging.INFO)

# Prevent duplicate handlers if imported multiple times
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    # Log file (rotates after ~1 MB, keeps 5 backups)
    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    # Console output
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


def log_info(message: str) -> None:
    logger.info(message)


def log_warning(message: str) -> None:
    logger.warning(message)


def log_error(message: str) -> None:
    logger.error(message)


def log_debug(message: str) -> None:
    logger.debug(message)