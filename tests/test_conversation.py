from ai.conversation import ConversationManager

conversation = ConversationManager()

conversation.add_user_message("Hello")

conversation.add_assistant_message(
    "Hello Muhammad Raffay!"
)

conversation.add_user_message(
    "What is Python?"
)

print(conversation.get_history())