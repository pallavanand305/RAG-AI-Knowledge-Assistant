import os

from sentence_transformers import SentenceTransformer

MODEL_NAME = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
_model = None


def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def generate_embeddings(chunks: list[str]) -> list[list[float]]:
    """Generate sentence embeddings for a list of text chunks."""
    model = get_model()
    return model.encode(chunks, show_progress_bar=False).tolist()
