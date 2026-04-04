# RAG AI Platform

A production-ready, microservices-based Retrieval-Augmented Generation (RAG) system. Upload documents, ask questions, get accurate context-aware answers powered by LLMs.

---

## Architecture

```
Client (Web / Postman)
        │
        ▼
api-gateway-service  (:8000)
        │
   ┌────┼────────────────┐
   ▼    ▼                ▼
auth  document-       query-processing-service
service ingestion-    (:8006)
(:8002) service            │
        (:8003)       ┌────┴────┐
            │         ▼         ▼
            └──► embedding-  llm-orchestration-
                 service     service
                 (:8004)     (:8005)
                    │
                 FAISS Vector Store (/data)

External:
  AWS S3  ← document-ingestion-service
```

### RAG Pipeline

```
Ingestion:  Upload → Chunk → Embed → Index (FAISS) → Store (S3)
Query:      Question → Embed → Similarity Search → Build Prompt → LLM → Answer
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| API Gateway | FastAPI |
| Auth | JWT (python-jose + bcrypt) |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Vector DB | FAISS (swappable to Pinecone/Chroma) |
| LLM | OpenAI GPT / Ollama (Mistral, LLaMA) |
| Document Parsing | pdfplumber + LangChain splitter |
| File Storage | AWS S3 |
| Containerization | Docker + Docker Compose |
| Orchestration | Kubernetes |
| CI/CD | GitHub Actions |

---

## Services

| Service | Port | Responsibility |
|---|---|---|
| api-gateway-service | 8000 | Single entry point, request routing |
| auth-service | 8002 | JWT registration, login, token verification |
| document-ingestion-service | 8003 | Upload, parse, chunk, trigger embedding |
| embedding-service | 8004 | Generate embeddings, FAISS index management |
| llm-orchestration-service | 8005 | LLM calls (OpenAI / Ollama), streaming |
| query-processing-service | 8006 | Retrieve context, build prompt, return answer |

---

## API Reference

```
POST   /api/v1/auth/login
POST   /api/v1/documents/upload
GET    /api/v1/documents/{id}
POST   /api/v1/query/ask
GET    /api/v1/health
```

### Example: Ask a question

```bash
curl -X POST http://localhost:8000/api/v1/query/ask \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is the refund policy?", "top_k": 5}'
```

### Example: Upload a document

```bash
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -H "Authorization: Bearer <token>" \
  -F "file=@/path/to/document.pdf"
```

---

## Quick Start

### Prerequisites

- Docker & Docker Compose
- AWS credentials (for S3)
- OpenAI API key (or Ollama running locally)

### 1. Clone and configure

```bash
git clone https://github.com/pallavanand305/RAG-AI-Knowledge-Assistant.git
cd RAG-AI-Knowledge-Assistant
cp .env.example .env
# Edit .env with your secrets
```

### 2. Start all services

```bash
docker compose up --build
```

### 3. Register a user and get a token

```bash
curl -X POST http://localhost:8002/register \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "securepass"}'

curl -X POST http://localhost:8002/login \
  -F "username=admin" -F "password=securepass"
```

### 4. Ingest a document

```bash
python scripts/ingest_sample.py --file docs/sample.pdf --token <your-jwt>
```

### 5. Ask a question

```bash
python scripts/ingest_sample.py --query "Summarize the document" --token <your-jwt>
```

---

## LLM Configuration

Switch between providers via `.env`:

```env
# OpenAI
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-3.5-turbo

# Ollama (local, free)
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_MODEL=mistral
```

---

## Project Structure

```
RAG-AI-Knowledge-Assistant/
├── services/
│   ├── api-gateway-service/
│   ├── auth-service/
│   ├── document-ingestion-service/
│   ├── embedding-service/
│   ├── llm-orchestration-service/
│   └── query-processing-service/
├── shared/
│   ├── configs/
│   ├── schemas/
│   └── utils/
├── infra/
│   └── kubernetes/
├── tests/
├── scripts/
├── .github/workflows/
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## AWS Resource Naming

```
rag-s3-bucket-prod        # S3 document storage
rag-ec2-backend-prod      # EC2 hosting
rag-api-gateway-prod      # API Gateway
rag-lambda-ingestion      # Optional Lambda trigger
```

---

## CI/CD

| Workflow | Trigger | Action |
|---|---|---|
| ci-rag-build.yml | Push / PR | Lint, test, Docker build |
| cd-rag-deploy.yml | Push to main | Build → ECR → Deploy to EC2 |

Required GitHub Secrets:
```
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
AWS_ACCOUNT_ID
EC2_HOST
EC2_USER
EC2_SSH_KEY
SECRET_KEY
OPENAI_API_KEY
```

---

## Kubernetes Deployment

```bash
kubectl apply -f infra/kubernetes/namespace.yaml
kubectl apply -f infra/kubernetes/deployments.yaml
kubectl apply -f infra/kubernetes/services.yaml
```

---

## Features

- Document upload (PDF, TXT)
- Text chunking + semantic embeddings
- FAISS vector similarity search
- RAG-powered question answering
- Streaming responses (SSE)
- JWT multi-user authentication
- Chat history support
- OpenAI + Ollama LLM support
- Docker Compose local dev
- Kubernetes production deployment
- GitHub Actions CI/CD
- AWS S3 document storage

---

## License

MIT
