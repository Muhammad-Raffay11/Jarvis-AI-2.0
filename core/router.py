"""
Command Router

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1
"""

from typing import Callable

from core.logger import log_info, log_warning


class CommandRouter:

    def __init__(self):

        self.commands: dict[str, Callable] = {}

    # -------------------------------------
    # Register command
    # -------------------------------------

    def register(self, command: str, function: Callable):

        command = command.lower().strip()

        self.commands[command] = function

        log_info(f"Registered command: {command}")

    # -------------------------------------
    # Execute command
    # -------------------------------------

    def execute(self, command: str) -> bool:

        command = command.lower().strip()

        # First try exact match
        if command in self.commands:

            log_info(f"Executing command: {command}")

            self.commands[command]()

            return True

        # Otherwise search inside sentence
        for keyword, function in self.commands.items():

            if keyword in command:

                log_info(f"Matched '{keyword}' inside '{command}'")

                function()

                return True

        log_warning(f"No plugin matched: {command}")

        return False

    # -------------------------------------
    # Available commands
    # -------------------------------------

    def list_commands(self):

        return sorted(self.commands.keys())