"""
Assistant Controller

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from core.database import DatabaseManager
from core.logger import log_info
from core.router import CommandRouter
from config.settings import WELCOME_MESSAGE
from config.settings import GOODBYE_MESSAGE

from plugins.plugin_manager import PluginManager
from voice.voice_manager import VoiceManager
from ai.vision.vision_manager import VisionManager

from ai.tool_calling.tool_selector import ToolSelector
from ai.tool_calling.tool_executor import ToolExecutor
from ai.ai_engine import AIEngine


class AssistantController:

    def __init__(self):

        log_info("Initializing Assistant Controller...")

        self.database = DatabaseManager()
        self.database.initialize()

        self.router = CommandRouter()

        self.plugin_manager = PluginManager(self.router)
        self.plugin_manager.load_plugins()

        self.voice = VoiceManager()

        self.ai = AIEngine()

        self.vision = VisionManager()

        self.tool_selector = ToolSelector()

        self.tool_executor = ToolExecutor(
            self.router
        )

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

        self.voice.speak(WELCOME_MESSAGE)

        while True:

            command = self.voice.listen()

            print(f"\nYou Said: {command}\n")

            if not command:
                continue

            if command.lower() == "exit":
                break

            self.run_command(command)

        log_info("Assistant started.")

    def run_command(self, command: str):

        command = command.strip()

        # ----------------------------
        # Built-in speak command
        # ----------------------------

        if command.startswith("speak "):

            self.voice.speak(command[6:])

            return

        lower = command.lower()

        # ----------------------------
        # Vision Commands
        # ----------------------------

        if "describe image" in lower:

            response = self.vision.describe_default_image()

            print(f"\nJarvis: {response}\n")

            self.voice.speak(response)

            return

        if "analyze image" in lower:

            response = self.vision.describe_default_image()

            print(f"\nJarvis: {response}\n")

            self.voice.speak(response)

            return

        if "describe screen" in lower:

            response = self.vision.describe_screen()

            print(f"\nJarvis: {response}\n")

            self.voice.speak(response)

            return

        # ----------------------------
        # Try plugins FIRST
        # ----------------------------

        handled = self.router.execute(command)

        if handled:

            return

        # ----------------------------
        # AI Tool Selection
        # ----------------------------

        tool = self.tool_selector.select(command)

        print("\nTool Selected:")
        print(tool)

        executed = self.tool_executor.execute(tool)

        if executed:

            return

        # ----------------------------
        # AI Chat
        # ----------------------------

        response = self.ai.ask(command)

        print(f"\nJarvis: {response}\n")

        self.voice.speak(response)

    def shutdown(self):

        self.voice.speak(GOODBYE_MESSAGE)

        self.database.close()

        log_info("Assistant shutdown.")