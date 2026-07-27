from ai.memory_search import MemorySearch

search = MemorySearch()

questions = [

    "What is my favorite language?",

    "Can you tell me my owner?",

    "What is my github username?"

]

for q in questions:

    print(q)

    print(search.search(q))

    print("-"*40)