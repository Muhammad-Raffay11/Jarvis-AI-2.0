"""
AI Tool Selector

Author: Muhammad Raffay
Project: Jarvis AI Assistant v2.5
"""

import json

from ai.ai_engine import AIEngine


class ToolSelector:

    def __init__(self):

        self.ai = AIEngine()

    def select(self, command: str):

        prompt = f"""
You are an AI routing engine.

Available tools:

1. browser
2. system
3. chat

If the user wants:

Open Google

Return

{{"tool":"browser","command":"google"}}

If user wants

Open Calculator

Return

{{"tool":"system","command":"calculator"}}

If user simply asks a question

Return

{{"tool":"chat"}}

Only return JSON.

User:

{command}
"""

        response = self.ai.ask(prompt)

        try:

            return json.loads(response)

        except Exception:

            return {

                "tool": "chat"

            }