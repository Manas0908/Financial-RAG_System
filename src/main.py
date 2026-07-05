"""
Main entry point for the Financial RAG System.
"""

from src.rag import FinancialRAG


def main():

    print("=" * 60)
    print("        📊 Financial RAG Assistant")
    print("=" * 60)

    print("Loaded Database : financial_reports")
    print("LLM             : Qwen2.5:7B")
    print("Vector DB       : ChromaDB")
    print("\nType 'exit' to quit.")

    rag = FinancialRAG()

    while True:

        print("\n" + "-" * 60)

        question = input("Ask a financial question: ")

        if question.lower() in ["exit", "quit"]:
            print("\nThank you for using Financial RAG Assistant!")
            break

        print("\nGenerating answer...\n")

        try:
            answer = rag.ask(question)

            print("=" * 60)
            print("📌 Question")
            print(question)

            print("\n✅ Answer")
            print(answer)

            print("=" * 60)

        except Exception as e:
            print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()