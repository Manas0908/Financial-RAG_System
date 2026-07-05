"""
Retriever module for the Financial RAG system.
"""

from src.config import (
    CHROMA_DB_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL,
)

from src.embeddings import load_embedding_model
from src.vectordb import create_client


class Retriever:

    def __init__(self):

        self.model = load_embedding_model(EMBEDDING_MODEL)

        self.client = create_client(str(CHROMA_DB_PATH))

        self.collection = self.client.get_collection(
            COLLECTION_NAME
        )

    def search(
        self,
        query: str,
        top_k: int = 3,
    ):

        query_embedding = self.model.encode(query)

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k,
        )

        return results