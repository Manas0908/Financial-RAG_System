"""
LLM utilities using Ollama.
"""

# pyrefly: ignore [missing-import]
import ollama


class FinancialLLM:

    def __init__(self, model_name: str = "qwen2.5:7b"):
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        """
        Generate a response using Ollama.
        """

        response = ollama.chat(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response["message"]["content"]