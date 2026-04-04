import os
import pickle

import faiss
import numpy as np

INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "/data/faiss.index")
META_PATH = os.getenv("FAISS_META_PATH", "/data/faiss_meta.pkl")

_index = None
_metadata: list[dict] = []


def _load_or_create_index(dim: int = 384) -> None:
    global _index, _metadata
    if os.path.exists(INDEX_PATH):
        _index = faiss.read_index(INDEX_PATH)
        with open(META_PATH, "rb") as f:
            _metadata = pickle.load(f)  # noqa: S301
    else:
        _index = faiss.IndexFlatL2(dim)
        _metadata = []


def _save_index() -> None:
    os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)
    faiss.write_index(_index, INDEX_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(_metadata, f)


def index_embeddings(
    doc_id: str, chunks: list[str], embeddings: list[list[float]]
) -> None:
    global _index, _metadata
    vectors = np.array(embeddings, dtype="float32")
    if _index is None:
        _load_or_create_index(dim=vectors.shape[1])
    _index.add(vectors)
    for chunk in chunks:
        _metadata.append({"doc_id": doc_id, "text": chunk})
    _save_index()


def similarity_search(query: str, top_k: int = 5) -> list[dict]:
    from services.embedder import generate_embeddings

    if _index is None:
        _load_or_create_index()
    query_vec = np.array(generate_embeddings([query]), dtype="float32")
    distances, indices = _index.search(query_vec, top_k)
    results = []
    for dist, idx in zip(distances[0], indices[0]):
        if idx < len(_metadata):
            results.append({**_metadata[idx], "score": float(dist)})
    return results
