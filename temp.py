from rag.engine import RAGEngine

engine = RAGEngine()

print("\nAIForge RAG Ready!\n")

while True:

    q = input("You : ")

    if q == "0":
        break

    answer = engine.chat(q)

    print()

    print(answer)

    print()
