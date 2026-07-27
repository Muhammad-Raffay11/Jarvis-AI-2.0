"""
Voice Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

from voice.tts import TextToSpeech
from voice.microphone import Microphone
from voice.speech import SpeechRecognizer


class VoiceManager:

    def __init__(self):

        self.tts = TextToSpeech()

        self.microphone = Microphone()

        self.recognizer = SpeechRecognizer()

    def speak(self, text: str):

        self.tts.speak(text)

    def listen(self):

        audio = self.microphone.record()

        text = self.recognizer.transcribe(
            audio,
            self.microphone.sample_rate
        )

        return text