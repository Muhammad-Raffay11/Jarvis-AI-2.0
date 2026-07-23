"""
Plugin Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from core.logger import log_info
from core.router import CommandRouter

from plugins.browser_plugin import BrowserPlugin


class PluginManager:

    def __init__(self, router: CommandRouter):

        self.router = router

        self.plugins = []

    def load_plugins(self) -> None:

        browser = BrowserPlugin()

        browser.register(self.router)

        self.plugins.append(browser)

        log_info("Browser Plugin Loaded")

    def list_plugins(self):

        return [
            plugin.__class__.__name__
            for plugin in self.plugins
        ]