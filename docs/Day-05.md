# Day 05 - Financial RAG Pipeline Integration

## Date
05 July 2026

---

# Objective

The objective of Day 05 was to complete the end-to-end Financial Retrieval-Augmented Generation (RAG) pipeline by integrating a local Large Language Model (LLM), implementing semantic retrieval using ChromaDB, and building an interactive application capable of answering questions from Apple's 2025 Annual Report.

---

# Work Completed

## 1. Local LLM Integration

Integrated the **Qwen2.5:7B** model using **Ollama**.

- Created a dedicated LLM module to communicate with the local model.
- Successfully generated responses from the local LLM.

---

## 2. Retriever Implementation

Developed the retriever module to perform semantic search.

### Implementation Details

- Connection to **ChromaDB**
- Query embedding generation
- Top-K semantic retrieval
- Context extraction from retrieved document chunks

---

## 3. Financial RAG Pipeline

Integrated all project modules into a complete RAG pipeline.

### Pipeline Flow

```
User Question
      ↓
Question Normalization
      ↓
Semantic Retrieval
      ↓
Context Generation
      ↓
Prompt Construction
      ↓
Qwen2.5 Local LLM
      ↓
Generated Answer
```

---

## 4. Financial Query Normalization

Implemented normalization for common financial terms to improve retrieval accuracy.

### Mappings

- **Revenue** → Total Net Sales
- **Profit** → Net Income
- **Income** → Earnings
- **Gross Profit** → Gross Margin
- **Operating Expenses** → Total Operating Expenses

This significantly improved retrieval quality for financial questions.

---

## 5. Prompt Routing

Implemented different prompt templates based on the type of user query.

### Supported Question Categories

- Fact Questions
- Summary Questions
- Comparison Questions
- List Questions

This improved response quality and consistency.

---

## 6. Prompt Engineering

Enhanced prompts to ensure the model:

- Uses only retrieved document context
- Avoids generating unsupported information
- Clearly reports unavailable information
- Produces structured and professional responses
- Includes document source references

---

## 7. Interactive CLI Application

Developed the main application interface.

### Features

- Interactive question-answer system
- Continuous user interaction
- Exit command support
- Professional console interface
- Automatic retrieval and response generation

---

## 8. System Testing

Validated the Financial RAG system using multiple financial queries.

### Test Cases Answered Successfully

- Total Revenue
- Product-wise Sales
- Gross Margin
- Operating Expenses
- Highest Revenue Product
- Financial Performance Summary

Verified all responses against Apple's 2025 Form 10-K.

---

# Challenges Faced

### Financial Terminology Differences

Apple's annual report uses "Net Sales" instead of "Revenue."

**Solution:** Implemented financial synonym normalization before semantic retrieval.

---

### Retrieval Accuracy

Some financial queries initially failed to retrieve the correct document sections.

**Solution:**
- Expanded financial keyword mapping.
- Increased semantic retrieval from Top-5 to Top-10 document chunks.

This significantly improved retrieval accuracy.

---

### Hallucination Prevention

The model occasionally attempted to complete missing information using pretrained knowledge.

**Solution:**
- Strengthened prompt instructions to use only retrieved context.
- Instructed the model to avoid guessing.
- Clearly indicate when information is unavailable.

---

# Concepts Learned

Today I learned:

- End-to-End RAG Architecture.
- Local LLM Integration using Ollama.
- Semantic Retrieval using ChromaDB.
- Query Normalization.
- Prompt Routing.
- Prompt Engineering.
- Context Construction for LLMs.
- Financial Information Retrieval.
- Grounded Response Generation.

---

# Technologies Used

- **Python**
- **PyPDF**
- **LangChain Text Splitters**
- **Sentence Transformers**
- **ChromaDB**
- **Ollama** (**Qwen2.5:7B**)
- **Hugging Face Embeddings**

---

# Outcome

Successfully completed the Financial RAG application capable of answering financial questions directly from Apple's 2025 Annual Report.

The system combines semantic retrieval, ChromaDB, prompt engineering, and a locally hosted Qwen2.5 model to generate accurate and context-aware financial responses.

---

# Progress in RAG Pipeline

✅ Load Financial PDF

✅ Extract Text

✅ Chunk Document

✅ Generate Embeddings

✅ Store Embeddings in ChromaDB

✅ Build Local Vector Database

✅ Perform Semantic Retrieval

✅ Connect Local LLM (Ollama)

✅ Generate Final Responses

---

# Project Status

Current pipeline:

```
User Question / Query
      ↓
Financial Query Normalization
      ↓
Semantic Retrieval (ChromaDB)
      ↓
Context & Prompt Construction
      ↓
Local LLM (Qwen2.5:7B via Ollama)
      ↓
Generated Answer
```

The complete end-to-end Financial RAG system is fully functional.

---

# Next Steps

- Support multiple financial reports (Apple, Microsoft, HDFC, ICICI).
- Add page-level citations.
- Implement hybrid search.
- Develop a Streamlit web interface.
- Compare multiple local LLMs (Qwen, Llama, Mistral).
- Add evaluation metrics for retrieval and response quality.