from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from services.llm import generate, generate_stream

app = FastAPI(title="LLM Orchestration Service", version="1.0.0")


class GenerateRequest(BaseModel):
    prompt: str
    max_tokens: int = 512
    temperature: float = 0.7


@app.get("/health")
async def health():
    return {"status": "ok", "service": "llm-orchestration-service"}


@app.post("/generate")
async def generate_response(req: GenerateRequest):
    response = generate(req.prompt, req.max_tokens, req.temperature)
    return {"response": response}


@app.post("/generate-stream")
async def generate_stream_response(req: GenerateRequest):
    return StreamingResponse(
        generate_stream(req.prompt, req.max_tokens, req.temperature),
        media_type="text/event-stream",
    )
