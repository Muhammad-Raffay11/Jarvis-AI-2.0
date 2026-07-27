from ai.ai_engine import AIEngine

engine = AIEngine()

print("=" * 60)
print("Jarvis AI Chat")
print("=" * 60)

while True:

    user = input("\nYou: ")

    if user.lower() == "exit":
        break

    if user.lower() == "clear":

        engine.clear()

        print("Conversation Cleared.")

        continue

    reply = engine.ask(user)

    print("\nJarvis:", reply)