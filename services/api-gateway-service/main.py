import os

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Gateway Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

RAG_BACKEND = os.getenv("RAG_BACKEND_URL", "http://query-processing-service:8006")
AUTH_SERVICE = os.getenv("AUTH_SERVICE_URL", "http://auth-service:8002")
INGESTION_SERVICE = os.getenv(
    "INGESTION_SERVICE_URL", "http://document-ingestion-service:8003"
)


@app.get("/api/v1/health")
async def health():
    return {"status": "ok", "service": "api-gateway-service"}


@app.post("/api/v1/auth/login")
async def login(payload: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{AUTH_SERVICE}/login", json=payload)
        return resp.json()


@app.post("/api/v1/documents/upload")
async def upload_document(payload: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{INGESTION_SERVICE}/ingest", json=payload)
        return resp.json()


@app.get("/api/v1/documents/{doc_id}")
async def get_document(doc_id: str):
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{INGESTION_SERVICE}/documents/{doc_id}")
        return resp.json()


@app.post("/api/v1/query/ask")
async def ask(payload: dict):
    async with httpx.AsyncClient() as client:
        resp = await client.post(f"{RAG_BACKEND}/ask", json=payload)
        return resp.json()
