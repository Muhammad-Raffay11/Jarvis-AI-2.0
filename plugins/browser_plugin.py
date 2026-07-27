"""
Browser Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1.0
"""

import webbrowser

from plugins.base_plugin import BasePlugin
from core.logger import log_info


class BrowserPlugin(BasePlugin):

    name = "Browser Plugin"
    version = "2.1.0"
    author = "Muhammad Raffay"
    description = "Open websites using the default browser."

    def __init__(self):

        super().__init__()

        self.commands = {
            "google": self.open_google,
            "youtube": self.open_youtube,
            "github": self.open_github,
        }

    def open_google(self):

        log_info("Opening Google")

        print("Opening Google...")

        webbrowser.open("https://www.google.com")

    def open_youtube(self):

        log_info("Opening YouTube")

        print("Opening YouTube...")

        webbrowser.open("https://www.youtube.com")

    def open_github(self):

        log_info("Opening GitHub")

        print("Opening GitHub...")

        webbrowser.open("https://github.com")