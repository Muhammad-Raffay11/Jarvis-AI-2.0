"""
SQLite Database Manager
Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from config.paths import DATABASE_PATH
from core.logger import log_error, log_info


class DatabaseManager:
    """Handles all SQLite database operations."""

    def __init__(self, db_path: Path = DATABASE_PATH):
        self.db_path = db_path
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()

    def initialize(self) -> None:
        """Create all required tables."""

        tables = [

            """
            CREATE TABLE IF NOT EXISTS notes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,

            """
            CREATE TABLE IF NOT EXISTS reminders(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reminder TEXT NOT NULL,
                reminder_time TEXT
            )
            """,

            """
            CREATE TABLE IF NOT EXISTS conversation_history(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        ]

        for table in tables:
            self.cursor.execute(table)

        self.connection.commit()

        log_info("Database initialized successfully.")

    def execute(
        self,
        query: str,
        parameters: tuple[Any, ...] = ()
    ) -> sqlite3.Cursor:
        """
        Execute INSERT, UPDATE, DELETE queries.
        """
        try:
            cursor = self.cursor.execute(query, parameters)
            self.connection.commit()
            return cursor

        except Exception as e:
            log_error(str(e))
            raise

    def fetch_all(
        self,
        query: str,
        parameters: tuple[Any, ...] = ()
    ):
        """Return all rows."""
        cursor = self.cursor.execute(query, parameters)
        return cursor.fetchall()

    def fetch_one(
        self,
        query: str,
        parameters: tuple[Any, ...] = ()
    ):
        """Return one row."""
        cursor = self.cursor.execute(query, parameters)
        return cursor.fetchone()

    def close(self) -> None:
        """Close database."""
        self.connection.close()