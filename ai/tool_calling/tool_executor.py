"""
Tool Executor

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.6
"""

from core.router import CommandRouter


class ToolExecutor:

    def __init__(self, router: CommandRouter):

        self.router = router

    def execute(self, tool_data: dict):

        tool = tool_data.get("tool")

        if tool == "chat":

            return False

        command = tool_data.get("command")

        if command:

            self.router.execute(command)

            return True

        return False