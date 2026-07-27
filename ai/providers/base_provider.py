"""
Base AI Provider

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """Return an AI response."""
        pass