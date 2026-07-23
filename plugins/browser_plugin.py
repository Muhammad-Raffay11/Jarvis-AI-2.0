"""
Browser Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import webbrowser

from core.logger import log_info
from core.router import CommandRouter
from plugins.base_plugin import BasePlugin


class BrowserPlugin(BasePlugin):

    def register(self, router: CommandRouter) -> None:

        router.register("google", self.open_google)
        router.register("youtube", self.open_youtube)
        router.register("github", self.open_github)

    def open_google(self) -> None:

        log_info("Opening Google")

        print("Opening Google...")

        webbrowser.open("https://www.google.com")

    def open_youtube(self) -> None:

        log_info("Opening YouTube")

        print("Opening YouTube...")

        webbrowser.open("https://www.youtube.com")

    def open_github(self) -> None:

        log_info("Opening GitHub")

        print("Opening GitHub...")

        webbrowser.open("https://github.com")