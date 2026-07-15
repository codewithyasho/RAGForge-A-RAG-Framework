from rag.engine import RAGEngine

engine = RAGEngine()

print("\nAIForge RAG Ready!\n")

while True:

    q = input("You : ")

    if q == "0":
        break

    result = engine.chat("127.0.0.1", q)

    print()

    print(f"[{result['provider'].upper()} / {result['model']}]")

    print(result['answer'])

    print()
