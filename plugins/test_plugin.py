from plugins.base_plugin import BasePlugin


class TestPlugin(BasePlugin):

    name = "Test Plugin"

    version = "1.0"

    author = "Muhammad Raffay"

    description = "Testing automatic loading."

    def __init__(self):

        super().__init__()

        self.commands = {

            "hello": self.hello

        }

    def hello(self):

        print("Hello from Test Plugin!")