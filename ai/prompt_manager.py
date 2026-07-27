"""
Prompt Manager

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.6
"""

from datetime import datetime

from ai.memory_context import MemoryContext


class PromptManager:

    def __init__(self):

        self.memory_context = MemoryContext()

        self.system_prompt = """
You are Jarvis.

You are an intelligent AI assistant.

Your owner is Muhammad Raffay.

Rules:

- Be friendly.
- Keep answers concise.
- Answer accurately.
- If asked to write code, write clean code.
- Remember information about your owner whenever possible.
- Use stored memories if they help answer the question.
- If you don't know something, admit it.
"""

    def build_prompt(
        self,
        history,
        user_message
    ):

        prompt = self.system_prompt

        prompt += "\n\n"

        prompt += f"Current Date: {datetime.now().strftime('%d %B %Y')}\n"

        prompt += f"Current Time: {datetime.now().strftime('%I:%M %p')}\n"

        # ----------------------------
        # Memory Context
        # ----------------------------

        prompt += "\n==============================\n"
        prompt += "KNOWN USER INFORMATION\n"
        prompt += "==============================\n\n"

        prompt += self.memory_context.build()

        prompt += "\n\n"

        # ----------------------------
        # Conversation
        # ----------------------------

        prompt += "==============================\n"
        prompt += "CONVERSATION\n"
        prompt += "==============================\n\n"

        for item in history:

            role = item["role"]

            content = item["content"]

            prompt += f"{role}: {content}\n"

        prompt += f"\nuser: {user_message}\n"

        prompt += "\nassistant:"

        return prompt