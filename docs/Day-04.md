# Day 04 - Building the Financial RAG Indexing Pipeline

## Date
04 July 2026

---

# Objective

Today's objective was to build the complete indexing pipeline of the Financial Retrieval-Augmented Generation (RAG) system.

The focus was to move from understanding document chunking to creating a complete workflow that loads financial reports, generates embeddings, stores them in a vector database, and prepares the project for semantic retrieval.

---

# Work Completed

## 1. Google Drive Setup

- Created a permanent project structure in Google Drive.
- Stored financial datasets inside the `RAG_Project` folder.
- Mounted Google Drive in Google Colab.
- Accessed files directly from Google Drive instead of uploading them each session.

---

## 2. PDF Loading

Loaded Apple's 2025 Form 10-K using **PyPDF**.

Successfully extracted text from all pages of the report.

### Results

- Total Pages: **80**
- Total Characters Extracted: **276,110**

---

## 3. Document Chunking

Implemented document chunking using LangChain's **RecursiveCharacterTextSplitter**.

### Configuration

- Chunk Size: **1000**
- Chunk Overlap: **200**

### Results

- Total Chunks Generated: **343**
- First Chunk Length: **991 characters**

---

## 4. Embedding Generation

Generated semantic vector embeddings for every document chunk.

### Model Used

- **all-MiniLM-L6-v2**

### Results

- Total Chunks: **343**
- Total Embeddings: **343**
- Embedding Dimension: **384**

### Learning

Embeddings convert natural language into numerical vectors while preserving semantic meaning.

These vectors allow the system to retrieve relevant information based on meaning instead of exact keyword matching.

---

## 5. Vector Database (ChromaDB)

Implemented a persistent ChromaDB vector database.

Stored:

- 343 document chunks
- 343 embedding vectors

Successfully created the first local vector database for the Financial RAG project.

---

## 6. Semantic Retrieval

Performed semantic search using ChromaDB.

### Example Query

> **"What was Apple's total revenue?"**

The system successfully retrieved the three most semantically similar document chunks.

### Observation

The retrieved chunks were financially relevant but did not always contain the exact revenue value.

This demonstrated that retrieval quality depends on:

- Embedding model selection
- Chunk size
- Chunk overlap
- Retrieval strategy

These parameters will be evaluated further during model comparison.

---

## 7. Local Project Migration

Migrated the prototype from Google Colab to the local **Finalyze** project.

Created a modular project structure with reusable Python modules.

Implemented and tested:

- `pdf_loader.py`
- `chunker.py`
- `embeddings.py`
- `vectordb.py`
- `build_database.py`

Successfully built a persistent local ChromaDB database containing all document embeddings.

---

# Challenges Faced

### LangChain Version Compatibility

Older tutorials used:

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
```

Latest versions require:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
```

Resolved by installing the updated package and modifying the import statement.

---

### Local Environment Setup

Configured a Python virtual environment for the project.

Resolved dependency installation and package import issues while migrating from Google Colab to the local development environment.

---

# Concepts Learned

Today I learned:

- Why financial documents must be chunked before retrieval.
- Importance of chunk size and chunk overlap.
- Why LLMs should not process entire documents directly.
- How RecursiveCharacterTextSplitter preserves context.
- How sentence embeddings represent semantic meaning.
- Difference between keyword search and semantic search.
- How ChromaDB stores vector embeddings.
- Difference between temporary in-memory storage and persistent vector databases.
- Importance of modular software architecture for AI applications.

---

# Progress in RAG Pipeline

✅ Load Financial PDF

✅ Extract Text

✅ Chunk Document

✅ Generate Embeddings

✅ Store Embeddings in ChromaDB

✅ Build Local Vector Database

✅ Perform Semantic Retrieval

⬜ Connect Local LLM (Ollama)

⬜ Generate Final Responses

---

# Project Status

Current pipeline:

Financial Report (PDF)

↓

PDF Loading

↓

Text Extraction

↓

Document Chunking

↓

Embedding Generation

↓

ChromaDB Storage

↓

Semantic Retrieval

The indexing phase of the Financial RAG system has been successfully completed.

---

# Next Steps

- Integrate a local LLM using Ollama.
- Implement `retriever.py`.
- Implement `llm.py`.
- Connect the retrieval and generation pipeline.
- Build `rag.py`.
- Create `main.py` for user interaction.
- Compare different open-source LLMs for financial question answering.