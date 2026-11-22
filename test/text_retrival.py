import sys
from pathlib import Path

# Find project root directory
project_root = Path(__file__).resolve().parent.parent

# Add project root to Python import path
sys.path.insert(0, str(project_root))

from src.embedding import load_embedding_model
from src.vectore_store import get_collection
from src.retrival import retrieve_chunks


print("Loading embedding model...")
model = load_embedding_model()

print("Connecting to ChromaDB...")
collection = get_collection()

question = input("\nEnter your question: ")

print("\nRetrieving relevant chunks...")
chunks = retrieve_chunks(
    question=question,
    model=model,
    collection=collection
)

print(f"\nRetrieved {len(chunks)} chunks.")

for i, chunk in enumerate(chunks, start=1):
    print(f"\n{'=' * 50}")
    print(f"CHUNK {i}")
    print("=" * 50)

    print(chunk["text"])

    print("\nSource:", chunk["metadata"]["document_name"])
    print("Page:", chunk["metadata"]["page_number"])
    print("Distance:", chunk["distance"])