"""
Text To Speech Engine
Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import asyncio
import os
import tempfile

import edge_tts
import pygame


class TextToSpeech:
    def __init__(self):

        # Voice Options:
        # en-US-GuyNeural
        # en-US-AriaNeural
        # en-GB-RyanNeural
        # en-GB-SoniaNeural

        self.voice = "en-US-GuyNeural"

        pygame.mixer.init()

    async def _generate_audio(self, text: str, filename: str):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice
        )

        await communicate.save(filename)

    def speak(self, text: str):

        print(f"\nJarvis: {text}\n")

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp3"
        )

        temp_file.close()

        asyncio.run(
            self._generate_audio(
                text,
                temp_file.name
            )
        )

        pygame.mixer.music.load(temp_file.name)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

        pygame.mixer.music.unload()

        os.remove(temp_file.name)