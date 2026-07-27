"""
File Plugin

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.8
"""

import os

from plugins.base_plugin import BasePlugin
from core.router import CommandRouter
from core.logger import log_info
from pathlib import Path
import os


class FilePlugin(BasePlugin):

    name = "File Plugin"

    version = "1.0.0"

    author = "Muhammad Raffay"

    description = "Open common Windows folders."

    commands = [
        "downloads",
        "documents",
        "desktop",
        "pictures",
        "music",
        "videos"
    ]

    def register(self, router: CommandRouter):

        router.register(
            "open downloads",
            self.open_downloads
        )

        router.register(
            "open documents",
            self.open_documents
        )

        router.register(
            "open desktop",
            self.open_desktop
        )

        router.register(
            "open pictures",
            self.open_pictures
        )

        router.register(
            "open music",
            self.open_music
        )

        router.register(
            "open videos",
            self.open_videos
        )

    def open_downloads(self):

        log_info("Opening Downloads")

        os.startfile(
            os.path.join(
                os.path.expanduser("~"),
                "Downloads"
            )
        )

    def open_documents(self):

        log_info("Opening Documents")

        os.startfile(
            os.path.join(
                os.path.expanduser("~"),
                "Documents"
            )
        )

    def open_desktop(self):

        desktop = Path.home() / "Desktop"

        if not desktop.exists():
            desktop = Path.home() / "OneDrive" / "Desktop"

        os.startfile(desktop)

    def open_pictures(self):

        log_info("Opening Pictures")

        os.startfile(
            os.path.join(
                os.path.expanduser("~"),
                "Pictures"
            )
        )

    def open_music(self):

        log_info("Opening Music")

        os.startfile(
            os.path.join(
                os.path.expanduser("~"),
                "Music"
            )
        )

    def open_videos(self):

        log_info("Opening Videos")

        os.startfile(
            os.path.join(
                os.path.expanduser("~"),
                "Videos"
            )
        )