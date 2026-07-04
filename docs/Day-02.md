# Day 02 - Internship Learning Log

**Date:** 02 July 2026

## Objective

Gain a deeper understanding of the core components of Retrieval-Augmented Generation (RAG) and prepare the project repository using Git.

---

## Tasks Completed

### RAG Concepts
- Studied embeddings and their role in semantic search.
- Learned why chunking is required for large documents.
- Understood how vector databases store embeddings.
- Learned the complete RAG workflow from document ingestion to answer generation.

### Model Research
Started researching open-source LLMs suitable for financial applications:
- Llama 3
- Qwen
- Mistral
- Phi

### Development Environment
- Created the project structure for **Finalyze**.
- Installed Git.
- Initialized a Git repository.
- Created documentation folders.
- Added project documentation files.
- Created a `.gitignore` file.
- Prepared the project for the first Git commit.

### Hardware Verification
Verified the development system specifications:
- Intel Core i7-13650HX
- 24 GB RAM
- NVIDIA RTX 4060 Laptop GPU (8 GB VRAM)
- NVMe SSD

Confirmed that the laptop is capable of running local open-source LLMs.

---

## Key Concepts Learned

### Embeddings
Embeddings convert text into numerical vectors so that text with similar meanings can be found efficiently using similarity search.

### Chunking
Chunking divides large documents into smaller sections before generating embeddings. This improves retrieval quality and ensures the LLM receives relevant context.

### Vector Database
A vector database stores embeddings and performs semantic similarity searches to retrieve the most relevant document chunks.

### Git
Git is a version control system used to track changes in source code and documentation throughout the project lifecycle.

---

## Challenges Faced

- Learned Git for the first time.
- Accidentally created `README.md` as a folder instead of a file.
- Misspelled `.gitignore` initially and corrected it.
- Understood the difference between Git and GitHub.

---

## Outcome

Successfully prepared the project repository, organized the documentation structure, and gained a solid understanding of the major components involved in a RAG system.

---

## Next Steps

- Complete the first Git commit.
- Create a GitHub repository.
- Set up the Python development environment.
- Install the required RAG libraries.
- Download and test a local LLM using Ollama.
- Begin implementing the first RAG Proof of Concept (POC).