
import chromadb

from src.config import CHROMA_DB_DIR


def get_collection():

    client = chromadb.PersistentClient(
        path=str(CHROMA_DB_DIR)
    )

    collection = client.get_or_create_collection(
        name="rag_documents",
        metadata={"hnsw:space": "cosine"}
    )

    return collection


def store_chunks(chunks, embeddings, collection):

    ids = [chunk["chunk_id"] for chunk in chunks]

    documents = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "document_name": chunk["document_name"],
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"]
        }
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    return collection
