"""
Plugin Loader

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1
"""

import importlib
import inspect
import pkgutil

from plugins.base_plugin import BasePlugin


class PluginLoader:

    def discover_plugins(self):

        discovered = []

        import plugins

        for module_info in pkgutil.iter_modules(plugins.__path__):

            module_name = module_info.name

            # Ignore internal modules
            if module_name.startswith("_"):
                continue

            if module_name in (
                "base_plugin",
                "plugin_manager",
                "plugin_registry",
                "internal",
            ):
                continue

            module = importlib.import_module(
                f"plugins.{module_name}"
            )

            for _, obj in inspect.getmembers(
                module,
                inspect.isclass,
            ):

                if (
                    issubclass(obj, BasePlugin)
                    and obj is not BasePlugin
                ):
                    discovered.append(obj())

        return discovered