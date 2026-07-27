"""
Base Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1.0
"""


class BasePlugin:

    # Plugin Information
    name = "Base Plugin"
    version = "1.0.0"
    author = "Muhammad Raffay"
    description = "Base class for all Jarvis plugins."

    def __init__(self):

        # Dictionary
        # Example:
        # {
        #     "google": self.open_google,
        #     "youtube": self.open_youtube
        # }

        self.commands = {}

    # -----------------------------
    # Register every command
    # -----------------------------

    def register(self, router):

        for command, function in self.commands.items():

            router.register(command, function)

    # -----------------------------
    # Check whether plugin supports command
    # -----------------------------

    def can_handle(self, command: str) -> bool:

        command = command.lower()

        return any(

            command.startswith(cmd.lower())

            for cmd in self.commands

        )

    # -----------------------------
    # Execute command automatically
    # -----------------------------

    def execute(self, command: str):

        command = command.lower()

        for cmd, function in self.commands.items():

            if command.startswith(cmd):

                return function()

        return None

    # -----------------------------
    # Plugin Information
    # -----------------------------

    def plugin_info(self):

        return {

            "name": self.name,

            "version": self.version,

            "author": self.author,

            "description": self.description

        }