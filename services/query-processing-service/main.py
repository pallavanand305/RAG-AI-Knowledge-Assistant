from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from services.llm_client import generate_response, generate_response_stream
from services.retriever import retrieve_relevant_chunks

app = FastAPI(title="Query Processing Service", version="1.0.0")


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    stream: bool = False
    chat_history: list[dict] = []


@app.get("/health")
async def health():
    return {"status": "ok", "service": "query-processing-service"}


@app.post("/ask")
async def ask(req: QueryRequest):
    # Step 1: Retrieve relevant chunks from vector store
    chunks = retrieve_relevant_chunks(req.query, req.top_k)

    # Step 2: Build context from retrieved chunks
    context = "\n\n".join([c["text"] for c in chunks])

    # Step 3: Stream or return full response
    if req.stream:
        return StreamingResponse(
            generate_response_stream(req.query, context, req.chat_history),
            media_type="text/event-stream",
        )

    answer = generate_response(req.query, context, req.chat_history)
    return {"answer": answer, "sources": chunks}
