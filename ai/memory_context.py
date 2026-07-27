"""
Memory Context

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.6
"""

from ai.memory import MemoryManager


class MemoryContext:

    def __init__(self):

        self.memory = MemoryManager()

    def build(self):

        memories = self.memory.list_memories()

        if not memories:
            return "No stored memories."

        text = ""

        for item in memories:

            text += f"{item['memory_key']} : {item['memory_value']}\n"

        return text