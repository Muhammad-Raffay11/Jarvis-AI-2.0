"""
Input Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.5
"""


class InputManager:

    def __init__(self):

        pass

    def process(self, text: str):

        if text is None:
            return ""

        return text.strip()