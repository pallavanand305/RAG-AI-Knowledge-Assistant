from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentMeta(BaseModel):
    doc_id: str
    filename: str
    s3_key: str
    chunks: int
    uploaded_at: datetime = datetime.utcnow()
    owner: Optional[str] = None

class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    stream: bool = False
    chat_history: list[dict] = []

class QueryResponse(BaseModel):
    answer: str
    sources: list[dict]
