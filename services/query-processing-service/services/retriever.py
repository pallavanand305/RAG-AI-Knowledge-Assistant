import os

import httpx

EMBEDDING_SERVICE_URL = os.getenv(
    "EMBEDDING_SERVICE_URL", "http://embedding-service:8004"
)


def retrieve_relevant_chunks(query: str, top_k: int = 5) -> list[dict]:
    """Retrieve top-k relevant chunks from the vector store via embedding service."""
    with httpx.Client() as client:
        resp = client.post(
            f"{EMBEDDING_SERVICE_URL}/search",
            json={"query": query, "top_k": top_k},
            timeout=30,
        )
        resp.raise_for_status()
    return resp.json().get("results", [])
