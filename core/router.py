"""
Command Router
Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from typing import Callable

from core.logger import log_info, log_warning


class CommandRouter:
    """
    Registers and executes commands.
    """

    def __init__(self):
        self.commands: dict[str, Callable] = {}

    def register(self, command: str, function: Callable) -> None:
        """
        Register a command with its corresponding function.
        """
        self.commands[command.lower()] = function
        log_info(f"Registered command: {command}")

    def execute(self, command: str) -> None:
        """
        Execute a registered command.
        """
        command = command.lower().strip()

        if command in self.commands:
            log_info(f"Executing command: {command}")
            self.commands[command]()
            return

        log_warning(f"Unknown command: {command}")
        print("Sorry, I don't know that command.")

    def list_commands(self) -> list[str]:
        """
        Return all registered commands.
        """
        return list(self.commands.keys())