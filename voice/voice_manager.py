"""
Voice Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from voice.tts import TextToSpeech


class VoiceManager:

    def __init__(self):

        self.tts = TextToSpeech()

    def speak(self, text: str):

        self.tts.speak(text)