
from src.config import CHUNK_SIZE, CHUNK_OVERLAP
from src.preprocessing import clean_text


def chunk_documents(documents: list[dict]) -> list[dict]:

    chunks = []

    step = CHUNK_SIZE - CHUNK_OVERLAP

    if step <= 0:
        raise ValueError(
            "CHUNK_OVERLAP must be smaller than CHUNK_SIZE"
        )

    for document in documents:

        text = clean_text(document["text"])

        if not text:
            continue

        start = 0
        chunk_index = 0

        while start < len(text):

            end = start + CHUNK_SIZE

            chunk_text = text[start:end].strip()

            if chunk_text:

                chunks.append({
                    "chunk_id": (
                        f"{document['document_name']}_"
                        f"page_{document['page_number']}_"
                        f"chunk_{chunk_index}"
                    ),
                    "document_name": document["document_name"],
                    "page_number": document["page_number"],
                    "chunk_index": chunk_index,
                    "text": chunk_text
                })

                chunk_index += 1

            if end >= len(text):
                break

            start += step

    return chunks
