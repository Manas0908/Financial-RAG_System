"""
ChromaDB utilities.
"""

# pyrefly: ignore [missing-import]
import chromadb


def create_client(db_path: str):
    """
    Create or connect to a persistent ChromaDB database.
    """

    return chromadb.PersistentClient(path=db_path)


def get_collection(client, collection_name: str):

    """
    Get or create a ChromaDB collection.
    """

    return client.get_or_create_collection(name=collection_name)


def add_documents(collection, chunks, embeddings):
    """
    Store document chunks and embeddings.
    """

    collection.add(
        ids=[f"chunk_{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings.tolist(),
    )


def query_collection(collection, query_embedding, n_results=3):
    """
    Search the vector database.
    """

    return collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )