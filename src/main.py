from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.embedding import load_embedding_model, generate_embeddings
from src.vectore_store import get_collection, store_chunks
from src.retrival import retrieve_chunks
from src.prompt_builder import build_prompt
from src.llm import get_llm_client, generate_answer


def build_index(model, collection):
    if collection.count() > 0:
        print("Existing vector database found.")
        print(f"Stored chunks: {collection.count()}")
        return

    print("Loading documents...")
    documents = load_documents()

    print("Chunking documents...")
    chunks = chunk_documents(documents)

    if not chunks:
        raise ValueError("No chunks were created from the documents.")

    print(f"Created {len(chunks)} chunks.")

    print("Generating embeddings...")
    embeddings = generate_embeddings(chunks, model)

    print("Storing chunks in Chroma...")
    store_chunks(chunks, embeddings, collection)

    print("Indexing completed successfully!")


def ask_question(question, model, collection, client):
    retrieved_chunks = retrieve_chunks(
        question=question,
        model=model,
        collection=collection
    )

    prompt = build_prompt(question, retrieved_chunks)

    answer = generate_answer(prompt, client)

    print("\nAnswer:")
    print(answer)

    print("\nSources:")
    seen_sources = set()

    for chunk in retrieved_chunks:
        metadata = chunk["metadata"]
        source = (
            metadata["document_name"],
            metadata["page_number"]
        )

        if source not in seen_sources:
            seen_sources.add(source)
            print(
                f"- {source[0]}, "
                f"Page {source[1]}"
            )


def main():
    print("Initializing RAG application...")

    model = load_embedding_model()
    collection = get_collection()
    client = get_llm_client()

    build_index(model, collection)

    print("\nRAG application is ready!")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Closing RAG application.")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            ask_question(question, model, collection, client)

        except Exception as error:
            print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()