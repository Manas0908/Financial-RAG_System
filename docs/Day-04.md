# Day 04 - Chunking Financial Documents

## Date
04 July 2026

---

## Objective

Today's objective was to understand and implement the chunking stage of the Retrieval-Augmented Generation (RAG) pipeline.

Instead of sending an entire financial report to an LLM, the document was divided into smaller meaningful chunks that can later be converted into embeddings and stored in a vector database.

---

## Work Completed

### Google Drive Setup

- Created a permanent project structure in Google Drive.
- Stored financial datasets in the RAG_Project folder.
- Mounted Google Drive in Google Colab.
- Read files directly from Google Drive instead of uploading them every session.

---

### PDF Loading

- Loaded Apple's 2025 Form 10-K using PyPDF.
- Successfully extracted text from all 80 pages.
- Combined the extracted text into a single string.

Output:

- Total Pages: 80
- Total Characters Extracted: 276110

---

### Chunking

Installed and used LangChain's RecursiveCharacterTextSplitter.

Configuration:

- Chunk Size: 1000
- Chunk Overlap: 200

Generated:

- Total Chunks: 343

Verified:

- First Chunk Length: 991 characters

---

## Challenges Faced

Encountered a version compatibility issue.

Older tutorials use:

from langchain.text_splitter import RecursiveCharacterTextSplitter

Latest versions require:

from langchain_text_splitters import RecursiveCharacterTextSplitter

Resolved by installing the latest package and updating the import statement.

---

## Concepts Learned

- Why documents must be chunked before retrieval.
- Importance of chunk size.
- Importance of chunk overlap.
- Why LLMs should not process entire documents.
- RecursiveCharacterTextSplitter creates context-preserving chunks.
- Chunk overlap prevents important information from being split incorrectly.

---

## Progress in RAG Pipeline

✅ Read PDF

✅ Extract Text

✅ Chunk Text

⬜ Generate Embeddings

⬜ Store in ChromaDB

⬜ Semantic Retrieval

⬜ Connect Local LLM

---

## Next Steps

- Generate embeddings for every chunk.
- Store embeddings inside ChromaDB.
- Perform semantic search.
- Move production-ready code into the Finalyze project.
- 
## Embedding Generation

Generated vector embeddings for every document chunk using the Sentence Transformers model:

Model Used:
- all-MiniLM-L6-v2

Results:

- Total Chunks: 343
- Total Embeddings: 343
- Embedding Dimension: 384

### Learning

Embeddings convert natural language into numerical vectors that preserve semantic meaning.

These vectors enable semantic similarity search, allowing the system to retrieve relevant information even when different words with similar meanings are used.

## Vector Database & Semantic Search

Implemented a ChromaDB vector database.

Stored:

- 343 document chunks
- 343 embeddings

Performed semantic retrieval using a natural language query.

Example Query:

"What was Apple's total revenue?"

The system successfully retrieved the three most semantically similar document chunks.

Observation:

The retrieved chunks were related to Apple's financial statements but did not always contain the exact revenue value. This highlights the importance of selecting appropriate embedding models and tuning retrieval parameters for financial documents.