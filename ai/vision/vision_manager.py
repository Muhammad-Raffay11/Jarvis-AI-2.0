"""
Vision Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.7
"""

import os

from google import genai
from PIL import Image
from dotenv import load_dotenv
import pyautogui


class VisionManager:

    def __init__(self):

        load_dotenv()

        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        self.model = "gemini-3.6-flash"

    def describe_image(self, image_path: str):

        image = Image.open(image_path)

        response = self.client.models.generate_content(
            model=self.model,
            contents=[
                "Describe this image in detail.",
                image
            ]
        )

        return response.text

    def describe_default_image(self):

        return self.describe_image(
            "tests/images/test.png"
        )

    def describe_screen(self):

        screenshot = pyautogui.screenshot()

        path = "temp_screen.png"

        screenshot.save(path)

        result = self.describe_image(path)

        return result