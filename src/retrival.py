
from src.config import TOP_K


def retrieve_chunks(
    question: str,
    model,
    collection,
    top_k: int = TOP_K
) -> list[dict]:

    # Stop if the database is empty
    total_records = collection.count()

    if total_records == 0:
        return []

    # Convert question into an embedding
    query_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    # Retrieve the closest chunks
    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, total_records),
        include=["documents", "metadatas", "distances"]
    )

    # Convert the response into a simple list of dictionaries
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks
