"""
Conversation Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from typing import List, Dict


class ConversationManager:
    """
    Stores conversation history and formats it
    for the AI provider.
    """

    def __init__(self, max_history: int = 10):

        self.max_history = max_history
        self.history: List[Dict[str, str]] = []

    def add_user_message(self, message: str):

        self.history.append(
            {
                "role": "user",
                "content": message
            }
        )

        self._trim()

    def add_assistant_message(self, message: str):

        self.history.append(
            {
                "role": "assistant",
                "content": message
            }
        )

        self._trim()

    def get_history(self):

        return self.history

    def clear(self):

        self.history.clear()

    def _trim(self):

        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]