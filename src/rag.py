"""
Financial RAG Pipeline
"""

from src.retriever import Retriever
from src.llm import FinancialLLM


class FinancialRAG:

    DEBUG = False   

    def __init__(self):
        self.retriever = Retriever()
        self.llm = FinancialLLM()

    def normalize_question(self, question: str) -> str:
        """
        Normalize common financial terms before retrieval.
        """

        synonyms = {
    "revenue": "total net sales",
    "sales revenue": "total net sales",
    "profit": "net income",
    "income": "earnings",

    "operating expenses": "total operating expenses selling general administrative research and development",
    "opex": "total operating expenses",
    "expenses": "total operating expenses",

    "gross profit": "gross margin",

    "iphone sales": "iphone net sales",
    "mac sales": "mac net sales",
    "ipad sales": "ipad net sales",
    "services revenue": "services net sales",
}

        normalized = question.lower()

        for key, value in synonyms.items():
            normalized = normalized.replace(key, value)

        return normalized

    def classify_question(self, question: str) -> str:
        """
        Determine the type of question.
        """

        question = question.lower()

        if any(word in question for word in [
            "summarize",
            "summary",
            "overview",
            "brief"
        ]):
            return "summary"

        elif any(word in question for word in [
            "highest",
            "largest",
            "lowest",
            "compare",
            "comparison",
            "better",
            "greater"
        ]):
            return "comparison"

        elif any(word in question for word in [
            "list",
            "show",
            "which products",
            "what products",
            "announced"
        ]):
            return "list"

        return "fact"

    def build_prompt(self, question_type, context, question):

        common_rules = """
Rules:
- Use ONLY the information provided in the context.
- Never use outside knowledge.
- Never guess or calculate values.
- If information is missing, clearly say:
  "I could not find this information in the provided financial report."
- Mention the source at the end.
"""

        if question_type == "summary":

            return f"""
You are an expert financial analyst.

{common_rules}

Context:
{context}

Question:
{question}

Generate a professional executive summary.

Format:

📊 Financial Summary

• Key Highlights
• Revenue
• Gross Margin
• Important Observations

📖 Source
Apple 2025 Form 10-K
"""

        elif question_type == "comparison":

            return f"""
You are an expert financial analyst.

{common_rules}

Context:
{context}

Question:
{question}

Compare the requested financial information.

Format:

📊 Comparison

Answer

Supporting Comparison

Conclusion

📖 Source
Apple 2025 Form 10-K
"""

        elif question_type == "list":

            return f"""
You are an expert financial analyst.

{common_rules}

Context:
{context}

Question:
{question}

List every available item from the context.

Never complete an incomplete list using your own knowledge.

Format:

📊 Answer

• Item 1
• Item 2
• Item 3

📖 Source
Apple 2025 Form 10-K
"""

        else:

            return f"""
You are an expert financial analyst.

{common_rules}

Context:
{context}

Question:
{question}

Answer every part of the user's question separately.

If multiple numerical values are present, include them.

Always explain the answer briefly.

Format:

📊 Answer

<Direct Answer>

📌 Supporting Information

• Point 1
• Point 2

📖 Source
Apple 2025 Form 10-K
"""

    def ask(self, question: str):

        normalized_question = self.normalize_question(question)

        question_type = self.classify_question(question)

        results = self.retriever.search(
            normalized_question,
            top_k=10
        )

        documents = results["documents"][0]

        if self.DEBUG:

            print("\n" + "=" * 70)
            print("Retrieved Chunks")
            print("=" * 70)

            for index, doc in enumerate(documents, start=1):

                print(f"\nChunk {index}\n")
                print(doc[:1000])
                print("-" * 70)

        context = "\n\n".join(documents)

        prompt = self.build_prompt(
            question_type,
            context,
            question
        )

        response = self.llm.generate(prompt)

        return response