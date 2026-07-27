"""
Plugin Registry

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1
"""


class PluginRegistry:

    def __init__(self):

        self._plugins = []

    def add(self, plugin):

        self._plugins.append(plugin)

    def all(self):

        return self._plugins

    def names(self):

        return [

            plugin.plugin_info()["name"]

            for plugin in self._plugins

        ]

    def count(self):

        return len(self._plugins)