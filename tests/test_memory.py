from ai.memory import MemoryManager

memory = MemoryManager()

memory.save_memory(
    "favorite_language",
    "Python"
)

memory.save_memory(
    "owner",
    "Muhammad Raffay"
)

print(memory.get_memory("favorite_language"))

print(memory.get_memory("owner"))

print()

print("All Memories")

for item in memory.list_memories():

    print(dict(item))