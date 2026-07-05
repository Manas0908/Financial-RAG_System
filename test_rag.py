from src.rag import FinancialRAG

rag = FinancialRAG()

question = "What was Apple's total revenue in 2025?"

print("=" * 60)
print("Question:")
print(question)

print("\nAnswer:\n")

answer = rag.ask(question)

print(answer)

print("=" * 60)