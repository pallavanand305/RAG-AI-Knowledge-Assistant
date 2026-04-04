from fastapi import FastAPI
from pydantic import BaseModel
from services.embedder import generate_embeddings
from services.vector_store_client import index_embeddings, similarity_search

app = FastAPI(title="Embedding Service", version="1.0.0")


class EmbedRequest(BaseModel):
    doc_id: str
    chunks: list[str]


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


@app.get("/health")
async def health():
    return {"status": "ok", "service": "embedding-service"}


@app.post("/embed-and-index")
async def embed_and_index(req: EmbedRequest):
    embeddings = generate_embeddings(req.chunks)
    index_embeddings(req.doc_id, req.chunks, embeddings)
    return {"doc_id": req.doc_id, "indexed": len(req.chunks)}


@app.post("/search")
async def search(req: SearchRequest):
    results = similarity_search(req.query, req.top_k)
    return {"results": results}
