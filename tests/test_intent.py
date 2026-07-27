from ai.intents.intent_engine import IntentEngine

engine = IntentEngine()

tests = [

    "Open Google",

    "Launch YouTube",

    "Go to GitHub",

    "What is Python?",

    "Explain AI"

]

for t in tests:

    print("-" * 50)

    print(t)

    print(engine.classify(t))