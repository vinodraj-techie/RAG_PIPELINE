
from sentence_transformers import SentenceTransformer

from src.config import EMBEDDING_MODEL_NAME


def load_embedding_model() -> SentenceTransformer:

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    return model


def generate_embeddings(
    chunks: list[dict],
    model: SentenceTransformer
):

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings
