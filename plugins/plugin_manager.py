"""
Plugin Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.8
"""

from core.logger import log_info
from core.router import CommandRouter

from plugins.browser_plugin import BrowserPlugin
from plugins.file_plugin import FilePlugin
from plugins.system_plugin import SystemPlugin


class PluginManager:
    """
    Loads and manages all Jarvis plugins.
    """

    def __init__(self, router: CommandRouter):

        self.router = router
        self.plugins = []

    # --------------------------------------------------
    # Load all plugins
    # --------------------------------------------------

    def load_plugins(self):

        # ---------------- Browser Plugin ----------------

        browser_plugin = BrowserPlugin()

        browser_plugin.register(self.router)

        self.plugins.append(browser_plugin)

        log_info(
            f"Loaded Plugin: {browser_plugin.name} v{browser_plugin.version}"
        )

        # ---------------- File Plugin ----------------

        file_plugin = FilePlugin()

        file_plugin.register(self.router)

        self.plugins.append(file_plugin)

        log_info(
            f"Loaded Plugin: {file_plugin.name} v{file_plugin.version}"
        )

        # ---------------- System Plugin ----------------

        system_plugin = SystemPlugin()

        system_plugin.register(self.router)

        self.plugins.append(system_plugin)

        log_info(
            f"Loaded Plugin: {system_plugin.name} v{system_plugin.version}"
        )

    # --------------------------------------------------
    # List installed plugins
    # --------------------------------------------------

    def list_plugins(self):

        plugin_list = []

        for plugin in self.plugins:

            plugin_list.append(
                {
                    "name": plugin.name,
                    "version": plugin.version,
                    "author": plugin.author,
                    "description": getattr(
                        plugin,
                        "description",
                        "No description available."
                    )
                }
            )

        return plugin_list