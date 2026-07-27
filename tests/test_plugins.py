from core.router import CommandRouter
from plugins.plugin_manager import PluginManager

router = CommandRouter()

manager = PluginManager(router)

manager.load_plugins()

print("=" * 60)

print("Installed Plugins")

print("=" * 60)

for plugin in manager.list_plugins():

    print(f"Name        : {plugin['name']}")
    print(f"Version     : {plugin['version']}")
    print(f"Author      : {plugin['author']}")
    print(f"Description : {plugin['description']}")
    print("-" * 60)