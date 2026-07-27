"""
Memory Search Module

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from ai.memory import MemoryManager


class MemorySearch:

    def __init__(self):

        self.memory = MemoryManager()

    def search(self, text):

        text = text.lower()

        memories = self.memory.list_memories()

        for item in memories:

            key = item["memory_key"]

            value = item["memory_value"]

            readable = key.replace("_", " ")

            if readable in text:

                return value

        return None