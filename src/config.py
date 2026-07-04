"""
Configuration settings for the Financial RAG project.
"""

from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset Directory
DATASET_DIR = BASE_DIR / "datasets"

# Financial Reports
APPLE_PDF = DATASET_DIR / "Apple" / "Apple_10K_2025.pdf"
MICROSOFT_PDF = DATASET_DIR / "Microsoft" / "Microsoft_10K_2025.pdf"
HDFC_PDF = DATASET_DIR / "HDFC_Bank" / "HDFC_Bank_Annual_Report_2025.pdf"
ICICI_PDF = DATASET_DIR / "ICICI_Bank" / "ICICI_Bank_Annual_Report_2025.pdf"

# Chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# ChromaDB
CHROMA_DB_PATH = BASE_DIR / "chroma_db"
COLLECTION_NAME = "financial_reports"