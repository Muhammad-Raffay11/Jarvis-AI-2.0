"""
Assistant Controller

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from core.database import DatabaseManager
from core.logger import log_info
from core.router import CommandRouter

from plugins.plugin_manager import PluginManager
from voice.voice_manager import VoiceManager


class AssistantController:

    def __init__(self):

        log_info("Initializing Assistant Controller...")

        self.database = DatabaseManager()
        self.database.initialize()

        self.router = CommandRouter()

        self.plugin_manager = PluginManager(self.router)
        self.plugin_manager.load_plugins()

        self.voice = VoiceManager()

        log_info("Assistant initialized successfully.")

    def start(self):

        print("=" * 60)
        print("      Welcome to Jarvis AI Assistant v2.0")
        print("=" * 60)

        print("\nAssistant Status : ONLINE")
        print("Database         : Connected")

        print("\nLoaded Plugins")

        for plugin in self.plugin_manager.list_plugins():
            print(f" • {plugin}")

        print("\nAvailable Commands")

        for command in self.router.list_commands():
            print(f" • {command}")

        self.voice.speak("Hello Muhammad Raffay. Jarvis is now online.")

        log_info("Assistant started.")

    def run_command(self, command: str):

        if command.startswith("speak "):

            text = command[6:]

            self.voice.speak(text)

            return

        self.router.execute(command)

    def shutdown(self):

        self.voice.speak("Goodbye. Have a nice day.")

        self.database.close()

        log_info("Assistant shutdown.")