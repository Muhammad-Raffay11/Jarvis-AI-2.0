"""
Gemini Provider

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.0
"""

import os

from dotenv import load_dotenv
from google import genai

from ai.providers.base_provider import BaseProvider


class GeminiProvider(BaseProvider):

    def __init__(self):

        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)

        self.model = os.getenv(
                "GEMINI_MODEL",
                "gemini-flash-latest"
            )

    def generate_response(self, prompt: str) -> str:
            try:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                )

                if response.text:
                    return response.text.strip()

                return "I couldn't generate a response."

            except Exception as e:
                return f"Gemini Error: {e}"