import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")

DEBUG = os.getenv("DEBUG", "True") == "True"

ASSISTANT_NAME = "Jarvis"

OWNER_NAME = "Muhammad Raffay"

SYSTEM_PROMPT = """
You are an intelligent AI assistant.

Rules:

- Be friendly.
- Be concise.
- Give accurate answers.
- Help with programming.
- Remember the user's preferences.
- If you don't know something, admit it.
"""

VERSION = "2.1"

WELCOME_MESSAGE = (
    f"Hello {OWNER_NAME}. "
    f"{ASSISTANT_NAME} is now online."
)

GOODBYE_MESSAGE = (
    "Goodbye. Have a nice day."
)