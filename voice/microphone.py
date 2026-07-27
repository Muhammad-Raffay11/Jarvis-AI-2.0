"""
Microphone Recorder

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import sounddevice as sd
import numpy as np


class Microphone:

    def __init__(
        self,
        sample_rate: int = 16000,
        channels: int = 1
    ):

        self.sample_rate = sample_rate
        self.channels = channels

    def record(self, duration: int = 5):

        print("\n🎤 Listening...")

        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype=np.float32
        )

        sd.wait()

        print("✅ Recording Finished.\n")

        return audio