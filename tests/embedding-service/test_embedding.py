import os
import sys

sys.path.insert(
    0, os.path.join(os.path.dirname(__file__), "../../services/embedding-service")
)

from services.embedder import generate_embeddings  # noqa: E402


def test_generate_embeddings_returns_correct_shape():
    chunks = ["Hello world", "RAG is powerful"]
    embeddings = generate_embeddings(chunks)
    assert len(embeddings) == 2
    assert len(embeddings[0]) == 384  # all-MiniLM-L6-v2 output dim


def test_generate_embeddings_non_empty():
    result = generate_embeddings(["test chunk"])
    assert result[0] is not None
    assert isinstance(result[0], list)
