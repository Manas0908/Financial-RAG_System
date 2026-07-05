# Internship Journal

## Day 1
- Learned AI, LLMs, and RAG fundamentals.
- Installed development tools.
- Created project structure.

---

## Day 2
- Learned embeddings, chunking, and vector databases.
- Set up Git and initialized the repository.
- Organized project documentation.

---

## Day 3
- Collected public financial reports.
- Created the first Google Colab notebook.
- Learned PDF ingestion using PyPDF.
- Successfully extracted text from Apple's 2025 Form 10-K.
- Completed the first stage of the RAG pipeline.

---

## Day 04

Today's work focused on document chunking, which is a critical stage in the Retrieval-Augmented Generation (RAG) pipeline.

Implemented Google Drive integration for persistent storage and extracted the complete Apple 2025 Form 10-K document. The extracted text consisted of 276,110 characters and was successfully divided into 343 chunks using LangChain's RecursiveCharacterTextSplitter with a chunk size of 1000 and chunk overlap of 200.

Also resolved a LangChain version compatibility issue by migrating to the latest langchain_text_splitters package.

---

## Day 05

Today's work completed the end-to-end integration of the Financial RAG pipeline.

Successfully integrated the local Qwen 2.5 (7B) model using Ollama and developed a semantic retriever module utilizing ChromaDB. Implemented key enhancements such as financial query normalization (e.g., mapping "Revenue" to "Total Net Sales" to align with Apple's report terminology), prompt routing, and hallucination control.

Built and tested an interactive CLI application to query Apple's 2025 Form 10-K, ensuring accurate and grounded answers directly from the retrieved context.