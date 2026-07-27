from ai.memory_extractor import MemoryExtractor

extractor = MemoryExtractor()

tests = [
    "My favorite language is Python",
    "My github username is Muhammad-Raffay11",
    "I study at Mehran University",
    "I live in Hyderabad",
]

for sentence in tests:

    print(sentence)

    print(extractor.extract(sentence))

    print("-" * 40)