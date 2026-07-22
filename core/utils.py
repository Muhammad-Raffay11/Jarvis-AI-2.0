"""
Utility functions for Jarvis AI Assistant v2.0

Author: Muhammad Raffay
"""

from __future__ import annotations

import getpass
import os
import platform
from datetime import datetime
from pathlib import Path


class Utils:
    """Common utility methods used throughout the project."""

    @staticmethod
    def current_time() -> str:
        """Return current time."""
        return datetime.now().strftime("%H:%M:%S")

    @staticmethod
    def current_date() -> str:
        """Return current date."""
        return datetime.now().strftime("%d-%m-%Y")

    @staticmethod
    def timestamp() -> str:
        """Return timestamp."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def username() -> str:
        """Return current Windows username."""
        return getpass.getuser()

    @staticmethod
    def operating_system() -> str:
        """Return OS information."""
        return f"{platform.system()} {platform.release()}"

    @staticmethod
    def python_version() -> str:
        """Return Python version."""
        return platform.python_version()

    @staticmethod
    def ensure_directory(path: Path) -> None:
        """Create directory if it doesn't exist."""
        path.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def file_exists(path: str | Path) -> bool:
        """Check if a file exists."""
        return Path(path).exists()

    @staticmethod
    def is_empty(text: str) -> bool:
        """Check if a string is empty."""
        return not text.strip()

    @staticmethod
    def separator(length: int = 60) -> str:
        """Return a separator line."""
        return "-" * length