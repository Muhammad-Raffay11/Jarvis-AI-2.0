"""
System Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.8
"""

import subprocess

from plugins.base_plugin import BasePlugin
from core.router import CommandRouter
from core.logger import log_info


class SystemPlugin(BasePlugin):

    name = "System Plugin"

    version = "1.0.0"

    author = "Muhammad Raffay"

    description = "Launch Windows system applications."

    commands = [
        "open notepad",
        "open calculator",
        "open paint",
        "open cmd",
        "open task manager"
    ]

    def register(self, router: CommandRouter):

        router.register(
            "open notepad",
            self.open_notepad
        )

        router.register(
            "open calculator",
            self.open_calculator
        )

        router.register(
            "open paint",
            self.open_paint
        )

        router.register(
            "open cmd",
            self.open_cmd
        )

        router.register(
            "open task manager",
            self.open_task_manager
        )

    def open_notepad(self):

        log_info("Opening Notepad")

        subprocess.Popen("notepad.exe")

    def open_calculator(self):

        log_info("Opening Calculator")

        subprocess.Popen("calc.exe")

    def open_paint(self):

        log_info("Opening Paint")

        subprocess.Popen("mspaint.exe")

    def open_cmd(self):

        log_info("Opening Command Prompt")

        subprocess.Popen("cmd.exe")

    def open_task_manager(self):

        log_info("Opening Task Manager")

        subprocess.Popen("taskmgr.exe")