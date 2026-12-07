# RAG AI Knowledge Assistant

A microservices-based Retrieval-Augmented Generation (RAG) project for document ingestion and question answering.

## What it does

- Provides a gateway API (`api-gateway-service`) that routes requests to backend services.
- Supports document upload/ingestion and question answering endpoints (gateway routes include auth login, document upload/get, and query ask).
- Includes separate services for auth, document ingestion, embeddings, LLM orchestration, and query processing.
- Uses a FAISS-based vector store path in the embedding service configuration (via docker-compose env vars).

## Tech stack

- Python / FastAPI (service code)
- Docker / Docker Compose
- FAISS + sentence-transformers (embedding service, per compose/env/README in repo)
- LLM providers configurable (OpenAI / Ollama via env)
- AWS S3 for document storage (ingestion service env)

## Project layout

- `services/` – microservices (api-gateway, auth, document-ingestion, embedding, llm-orchestration, query-processing)
- `shared/` – shared code/utilities
- `infra/` – infrastructure assets
- `scripts/` – helper scripts
- `tests/` – tests
- `docker-compose.yml` – local multi-service setup

## Setup

### Prerequisites

- Docker and Docker Compose
- API keys/credentials required by configured providers (e.g., OpenAI and/or AWS S3), depending on usage

### Configure

```bash
copy .env.example .env
```

Update `.env` with required values (secrets, S3/LLM settings).

## Run

```bash
docker compose up --build
```

Gateway default port (from compose): `http://localhost:8000`

## Usage example

Health check:

```bash
curl http://localhost:8000/api/v1/health
```

Ask a question (through gateway):

```bash
curl -X POST http://localhost:8000/api/v1/query/ask ^
  -H "Content-Type: application/json" ^
  -d "{\"query\":\"What is in the uploaded documents?\",\"top_k\":5}"
```

## Notes

- Some routes/services may require authentication and configured external services (S3/LLM). See service code and `.env.example` for exact requirements.
