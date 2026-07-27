"""
Long-Term Memory Manager
Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import sqlite3
from pathlib import Path


class MemoryManager:

    def __init__(self, db_path="data/jarvis.db"):

        self.db_path = db_path
        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row

        self.create_table()

    def create_table(self):

        cursor = self.connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            memory_key TEXT UNIQUE,

            memory_value TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.connection.commit()

    def save_memory(self, key, value):

        cursor = self.connection.cursor()

        cursor.execute("""
        INSERT OR REPLACE INTO memories
        (memory_key,memory_value)

        VALUES (?,?)
        """,(key,value))

        self.connection.commit()

    def get_memory(self,key):

        cursor = self.connection.cursor()

        cursor.execute("""
        SELECT memory_value
        FROM memories
        WHERE memory_key=?
        """,(key,))

        row = cursor.fetchone()

        if row:
            return row["memory_value"]

        return None

    def delete_memory(self,key):

        cursor=self.connection.cursor()

        cursor.execute("""
        DELETE FROM memories
        WHERE memory_key=?
        """,(key,))

        self.connection.commit()

    def list_memories(self):

        cursor=self.connection.cursor()

        cursor.execute("""
        SELECT *
        FROM memories
        ORDER BY created_at DESC
        """)

        return cursor.fetchall()

    def close(self):

        self.connection.close()