"""
Base Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from abc import ABC, abstractmethod

from core.router import CommandRouter


class BasePlugin(ABC):
    """
    Base class for every Jarvis plugin.
    """

    @abstractmethod
    def register(self, router: CommandRouter) -> None:
        """
        Register plugin commands with the router.
        """
        pass