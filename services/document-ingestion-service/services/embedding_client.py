import os

import httpx

EMBEDDING_SERVICE_URL = os.getenv(
    "EMBEDDING_SERVICE_URL", "http://embedding-service:8004"
)


def generate_and_index_embeddings(doc_id: str, chunks: list[str]) -> dict:
    """Send chunks to embedding service for vectorization and indexing."""
    payload = {"doc_id": doc_id, "chunks": chunks}
    with httpx.Client() as client:
        resp = client.post(
            f"{EMBEDDING_SERVICE_URL}/embed-and-index", json=payload, timeout=60
        )
        resp.raise_for_status()
        return resp.json()
