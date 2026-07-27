from ai.conversation import ConversationManager
from ai.prompt_manager import PromptManager

conversation = ConversationManager()

conversation.add_user_message("Hello")

conversation.add_assistant_message(
    "Hello Muhammad Raffay!"
)

conversation.add_user_message(
    "Teach me Python."
)

builder = PromptManager()

prompt = builder.build_prompt(
    conversation.get_history(),
    "Who created Python?"
)

print(prompt)