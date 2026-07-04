"""
Embedding generation utilities.
"""

# pyrefly: ignore [missing-import]
from sentence_transformers import SentenceTransformer


def load_embedding_model(
    model_name: str = "all-MiniLM-L6-v2",
):
    """
    Load the sentence transformer model.
    """

    return SentenceTransformer(model_name)


def generate_embeddings(
    model,
    chunks: list[str],
):
    """
    Generate embeddings for document chunks.
    """

    return model.encode(chunks)