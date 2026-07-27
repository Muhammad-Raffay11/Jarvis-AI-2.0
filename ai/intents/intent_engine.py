"""
Intent Engine

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.1
"""


class IntentEngine:

    def __init__(self):

        self.browser_keywords = [

            "google",
            "youtube",
            "github"

        ]

    def classify(self, command: str):

        command = command.lower()

        for keyword in self.browser_keywords:

            if keyword in command:

                return {

                    "type": "plugin",

                    "plugin": "browser",

                    "command": keyword

                }

        return {

            "type": "ai",

            "prompt": command

        }