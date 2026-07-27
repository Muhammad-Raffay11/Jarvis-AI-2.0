from ai.memory import MemoryManager

memory = MemoryManager()

print("Saved Memories:\n")

for item in memory.list_memories():
    print(dict(item))