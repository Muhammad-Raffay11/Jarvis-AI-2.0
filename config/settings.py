import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "")

NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")

DEBUG = os.getenv("DEBUG", "True") == "True"