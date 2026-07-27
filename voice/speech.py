"""
Speech Recognition Engine

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import tempfile
import scipy.io.wavfile as wav

from faster_whisper import WhisperModel


class SpeechRecognizer:

    def __init__(self):

        print("Loading Whisper Tiny Model...")

        self.model = WhisperModel(
            "tiny.en",
            device="cpu",
            compute_type="int8"
        )

        print("Whisper Loaded Successfully.\n")

    def transcribe(self, audio, sample_rate):

        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as temp:

            wav.write(
                temp.name,
                sample_rate,
                (audio * 32767).astype("int16")
            )

            segments, _ = self.model.transcribe(temp.name)

        text = ""

        for segment in segments:
            text += segment.text

        return text.strip()