# Open Source LLM Model Comparison

## Objective

Evaluate the open-source Large Language Model used in the financial RAG application.

---

## Model Details

| Model        | Parameters | Runs Locally | Strengths                                                                                                                     | Weaknesses                                                                      | Finance Suitability | Notes                                                                                                       |
| :----------- | :--------- | :----------- | :---------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------ | :------------------ | :---------------------------------------------------------------------------------------------------------- |
| **Qwen 2.5** | 7B         | Yes (Ollama) | Excellent mathematics/coding capabilities, high precision on numeric reasoning, strong multilingual support, dense knowledge. | Slightly higher latency on very long prompts compared to lighter architectures. | Very High           | **Current active model** in the Finalyze pipeline. Shows the highest precision with numeric financial data. |

---

## Notes & Observations

- **Active Pipeline:** The RAG pipeline currently utilizes the **Qwen 2.5 (7B)** model integrated via **Ollama**.
- **Evaluation Criteria:** The model is selected and evaluated based on parameter size, local run capability, mathematical/financial accuracy, potential computational limitations, and overall suitability for processing complex annual reports.

---

## Future Models to Compare

As the project progresses, we plan to expand our comparison and test the following open-source LLMs in our pipeline:

- **Llama 3 / 3.1 (8B):** 
- **Mistral (7B):** 
- **Phi-3 (3.8B):**