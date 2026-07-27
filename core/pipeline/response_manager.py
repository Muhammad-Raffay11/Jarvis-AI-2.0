"""
Response Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.5
"""


class ResponseManager:

    def __init__(self, voice):

        self.voice = voice

    def respond(self, text: str):

        print(f"\nJarvis: {text}\n")

        self.voice.speak(text)