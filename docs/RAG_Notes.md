# RAG Notes

1. What is AI?
AI is the ability of machines to perform tasks that normally require human intelligence, like learning, reasoning, and problem-solving.

2. What is Machine Learning?
A type of AI where computers learn patterns from data instead of being explicitly programmed.

3. What is Deep Learning?
A branch of ML that uses neural networks with many layers to solve complex problems.

4. What is NLP?
Natural Language Processing helps computers understand and generate human language.

5. What is an LLM?
A Large Language Model is an AI trained on huge amounts of text to understand and generate language.

6. What is a Transformer?
A neural network architecture that understands relationships between words using attention.

7. What is RAG?
Retrieval-Augmented Generation retrieves relevant information before the LLM generates an answer.

8. Why do we need RAG?
To reduce hallucinations and answer using up-to-date or private data.

9. RAG vs Fine-tuning?
RAG retrieves documents; fine-tuning changes the model itself.

10. What is RAG Architecture?
Documents → Chunking → Embeddings → Vector DB → Retrieval → LLM → Answer.

11. What are Embeddings?
Numerical vectors that represent the meaning of text.

12. What is Chunking?
Splitting large documents into smaller pieces.

13. What are Chunk Size & Overlap?
Chunk size is the length of each piece; overlap repeats some text to preserve context.

14. What is a Vector Database?
A database that stores embeddings for semantic search.

15. What is Semantic Search?
Searching by meaning instead of exact words.

16. What is Tokenization?
Breaking text into smaller units called tokens.

17. What is Prompt Engineering?
Writing clear prompts to get better AI responses.

18. What are Local LLMs?
LLMs that run on your own computer without the cloud.

19. What is Hugging Face?
A platform for AI models, datasets, and ML tools.

20. What is Ollama?
A tool for running open-source LLMs locally.

21. What is ChromaDB?
A lightweight open-source vector database.

22. What is FAISS?
A library by Meta for fast similarity search on vectors.

23. What is LangChain?
A framework for building LLM and RAG applications.

24. What is LlamaIndex?
A framework that connects LLMs with external data.

25. What is CUDA?
NVIDIA technology that lets AI use GPUs for faster processing.

26. GPU vs CPU?
GPU is much faster for AI because it processes many tasks in parallel.

27. What are Open Source Models?
Free AI models like Llama, Mistral, Gemma, and Qwen.

28. What are Financial LLMs?
LLMs specialized for financial analysis and finance-related tasks.

29. What is the RAG Pipeline?
Load documents → Chunk → Embed → Store → Retrieve → LLM → Answer.

30. Researched Concepts:
Attention, Context Window, Cosine Similarity, Top-k, MMR, Hybrid Search, LoRA, QLoRA, Quantization, Re-ranking. Detailed notes on these concepts have been added at the end of this document.

# Chunking

## What is Chunking?

Chunking is the process of dividing a large document into smaller pieces before generating embeddings.

---

## Why is Chunking Required?

Large Language Models cannot efficiently process very large documents due to context window limitations.

Instead of processing the complete document, the RAG system retrieves only the relevant chunks.

---

## Chunk Size

Chunk Size defines the maximum amount of text stored inside one chunk.

Example:

Chunk Size = 1000 characters

---

## Chunk Overlap

Chunk Overlap repeats a small portion of text between consecutive chunks.

Example:

Chunk 1
ABCDEFGHIJ

Chunk 2
FGHIJKLMNO

The overlapping text helps preserve context.

---

## Why RecursiveCharacterTextSplitter?

RecursiveCharacterTextSplitter attempts to split text at natural boundaries such as paragraphs, line breaks, and spaces instead of cutting words in the middle.

---

## Advantages

- Preserves context
- Faster retrieval
- Better semantic search
- Improved answer quality
- Reduces hallucinations

---

## Our Configuration

Chunk Size: 1000

Chunk Overlap: 200

Document:

Apple 2025 Form 10-K

Total Characters:

276110

Total Chunks:

343

---

# Retrieval & Generation Concepts

## Attention

The mechanism in Transformer architectures that allows the model to dynamically focus on different parts of the input text when processing and generating language. It computes soft weights between tokens to understand their contextual relationship, regardless of their distance in the text.

---

## Context Window

The maximum number of tokens (words, subwords, or characters) that a Large Language Model can accept and process in a single prompt and generation cycle. If a prompt exceeds the context window, the model will lose older or trailing context, resulting in incomplete or inaccurate generation.

---

## Cosine Similarity

A mathematical metric used to determine how similar two vectors (such as document chunk embeddings and a query embedding) are in a multi-dimensional space. It measures the cosine of the angle between them:
- **1.0:** The vectors point in the identical direction (highly similar).
- **0.0:** The vectors are orthogonal (no similarity).
- **-1.0:** The vectors point in opposite directions.

---

## Top-K Retrieval

A search parameter that specifies the number (`k`) of most semantically relevant document chunks to retrieve from the vector database for a given user query. In our Day 05 testing, increasing `k` from Top-5 to Top-10 helped retrieve the correct context sections for complex financial questions.

---

## Maximal Marginal Relevance (MMR)

A retrieval technique that balances semantic relevance with document diversity. Instead of returning the absolute top-K most similar chunks (which might contain redundant information), MMR retrieves a diverse set of chunks to give the LLM a broader range of unique information.

---

## Hybrid Search

A search strategy that combines traditional keyword-based search (such as **BM25**) with dense vector-based semantic search. By merging these scores, the system benefits from both exact word matching (ideal for product codes, dates, and strict numbers) and conceptual semantic matching.

---

# Model Optimization & Fine-Tuning

## Quantization

A process that reduces the numerical precision of a model's weights (e.g., converting them from 16-bit floating-point numbers `FP16` to 8-bit `INT8` or 4-bit `INT4` integers). This significantly decreases the model's disk and memory (VRAM) footprint, enabling large models to run on consumer hardware (such as local laptops) with minimal loss in accuracy.

---

## Low-Rank Adaptation (LoRA)

A Parameter-Efficient Fine-Tuning (PEFT) technique. Instead of updating all billions of parameters in a base model during training, LoRA freezes the original weights and inserts small, trainable rank-decomposition matrices into the network layers. This reduces training times and resource requirements.

---

## Quantized Low-Rank Adaptation (QLoRA)

An extension of LoRA where the base model is quantized to 4-bit precision first, and training updates are backpropagated through the low-rank adaptation matrices. This allows high-quality fine-tuning of large models on single consumer-grade GPUs.

---

## Re-ranking

A two-stage retrieval technique. In the first stage, a fast, lightweight retriever (bi-encoder) pulls a larger number of candidate chunks (e.g., top-50). In the second stage, a more powerful but computationally heavier model (cross-encoder re-ranker) recalculates the similarity scores of those candidate chunks and re-orders them to ensure the most relevant chunks are at the top.