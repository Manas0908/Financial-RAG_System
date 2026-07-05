from src.llm import FinancialLLM

llm = FinancialLLM()

response = llm.generate(
    "What is Apple's main business?"
)

print(response)