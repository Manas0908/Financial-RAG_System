"""
Build the ChromaDB database from a financial report.
"""

from src.config import (
    APPLE_PDF,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    EMBEDDING_MODEL,
    CHROMA_DB_PATH,
    COLLECTION_NAME,
)

from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from src.embeddings import (
    load_embedding_model,
    generate_embeddings,
)
from src.vectordb import (
    create_client,
    get_collection,
    add_documents,
)


def main():

    print("=" * 50)
    print("Financial RAG Database Builder")
    print("=" * 50)

    # Load PDF
    print("\n[1/6] Loading PDF...")
    text = load_pdf(str(APPLE_PDF))
    print(f"✓ Loaded {len(text)} characters")

    # Create Chunks
    print("\n[2/6] Creating Chunks...")
    chunks = create_chunks(
        text,
        CHUNK_SIZE,
        CHUNK_OVERLAP,
    )
    print(f"✓ Created {len(chunks)} chunks")

    # Load Embedding Model
    print("\n[3/6] Loading Embedding Model...")
    model = load_embedding_model(EMBEDDING_MODEL)
    print("✓ Model Loaded")

    # Generate Embeddings
    print("\n[4/6] Generating Embeddings...")
    embeddings = generate_embeddings(model, chunks)
    print(f"✓ Generated {len(embeddings)} embeddings")

    # Connect to ChromaDB
    print("\n[5/6] Connecting to ChromaDB...")
    client = create_client(str(CHROMA_DB_PATH))

    # Delete old collection (if it exists)
    try:
        client.delete_collection(COLLECTION_NAME)
        print("✓ Previous collection removed")
    except Exception:
        print("✓ No previous collection found")

    collection = get_collection(
        client,
        COLLECTION_NAME,
    )

    add_documents(
        collection,
        chunks,
        embeddings,
    )

    # Finish
    print("\n[6/6] Finalizing...")
    print(f"✓ Documents Stored : {collection.count()}")

    print("\n" + "=" * 50)
    print("Database Built Successfully!")
    print("=" * 50)


if __name__ == "__main__":
    main()