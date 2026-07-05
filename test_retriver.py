from src.retriever import Retriever

retriever = Retriever()

question = "What was Apple's total revenue in 2025?"

results = retriever.search(question)

documents = results["documents"][0]

print("=" * 60)

for i, doc in enumerate(documents, start=1):

    print(f"\nResult {i}\n")
    print(doc[:700])