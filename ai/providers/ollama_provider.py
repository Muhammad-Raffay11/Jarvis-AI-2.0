"""
Ollama Provider

Coming Soon
"""

from ai.providers.base_provider import BaseProvider


class OllamaProvider(BaseProvider):

    def generate_response(self, prompt: str) -> str:

        return "Ollama provider is not implemented yet."