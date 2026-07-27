import os

from dotenv import load_dotenv

from ai.memory_extractor import MemoryExtractor
from ai.conversation import ConversationManager
from ai.prompt_manager import PromptManager
from ai.memory_search import MemorySearch

from ai.providers.gemini_provider import GeminiProvider
from ai.providers.ollama_provider import OllamaProvider
from ai.memory import MemoryManager


class AIEngine:

    def __init__(self):

        load_dotenv()

        provider = os.getenv(
            "AI_PROVIDER",
            "gemini"
        ).lower()

        if provider == "gemini":

            self.provider = GeminiProvider()

        else:

            self.provider = OllamaProvider()

        self.conversation = ConversationManager()

        self.prompt_builder = PromptManager()

        self.memory = MemoryManager()

        self.extractor = MemoryExtractor()

        self.memory_search = MemorySearch()
        

    def ask(self, user_message):

        memory = self.extractor.extract(user_message)

        if memory:

            key, value = memory

            self.memory.save_memory(key, value)

            return f"Okay, I'll remember that your {key.replace('_',' ')} is {value}."

        memory = self.memory_search.search(user_message)

        if memory:

            return memory

        lower = user_message.lower()

        if lower.startswith("remember that"):

            text = user_message[14:].strip()

            if " is " in text:

                key,value = text.split(" is ",1)

                key = key.strip().replace(" ","_")

                value = value.strip()

                self.memory.save_memory(key,value)

                return f"I'll remember that your {key.replace('_',' ')} is {value}."

        prompt = self.prompt_builder.build_prompt(
            self.conversation.get_history(),
            user_message
        )

        response = self.provider.generate_response(
            prompt
        )

        self.conversation.add_user_message(
            user_message
        )

        self.conversation.add_assistant_message(
            response
        )

        return response

    def clear(self):

        self.conversation.clear()