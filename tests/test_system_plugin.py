from core.router import CommandRouter
from plugins.system_plugin import SystemPlugin

router = CommandRouter()

plugin = SystemPlugin()

plugin.register(router)

print("Registered Commands:")

for command in router.list_commands():
    print("-", command)