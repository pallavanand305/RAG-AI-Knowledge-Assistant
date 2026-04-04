import uuid

from fastapi import FastAPI, File, HTTPException, UploadFile
from services.chunker import chunk_document
from services.embedding_client import generate_and_index_embeddings
from services.s3_service import upload_to_s3

app = FastAPI(title="Document Ingestion Service", version="1.0.0")

ALLOWED_TYPES = {"application/pdf", "text/plain"}


@app.get("/health")
async def health():
    return {"status": "ok", "service": "document-ingestion-service"}


@app.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400, detail="Only PDF and TXT files are supported"
        )

    doc_id = str(uuid.uuid4())
    content = await file.read()

    # Step 1: Upload raw file to S3
    s3_key = upload_to_s3(content, file.filename, doc_id)

    # Step 2: Chunk the document
    chunks = chunk_document(content, file.content_type)

    # Step 3: Generate embeddings and index in vector store
    generate_and_index_embeddings(doc_id, chunks)

    return {
        "doc_id": doc_id,
        "s3_key": s3_key,
        "chunks": len(chunks),
        "status": "indexed",
    }
