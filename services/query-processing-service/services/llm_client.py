import os
from typing import Generator

import httpx

LLM_SERVICE_URL = os.getenv(
    "LLM_SERVICE_URL", "http://llm-orchestration-service:8005"
)


def build_prompt(query: str, context: str, chat_history: list[dict]) -> str:
    history_text = "\n".join(
        f"{m['role'].capitalize()}: {m['content']}" for m in chat_history[-6:]
    )
    history_block = f"Chat History:\n{history_text}\n\n" if history_text else ""
    return (
        "You are a helpful AI assistant. Use the context below to answer the question.\n"
        'If the answer is not in the context, say "I don\'t have enough information."\n\n'
        f"Context:\n{context}\n\n"
        f"{history_block}"
        f"Question: {query}\nAnswer:"
    )


def generate_response(query: str, context: str, chat_history: list[dict]) -> str:
    prompt = build_prompt(query, context, chat_history)
    with httpx.Client() as client:
        resp = client.post(
            f"{LLM_SERVICE_URL}/generate",
            json={"prompt": prompt},
            timeout=60,
        )
        resp.raise_for_status()
    return resp.json().get("response", "")


def generate_response_stream(
    query: str, context: str, chat_history: list[dict]
) -> Generator:
    prompt = build_prompt(query, context, chat_history)
    with httpx.Client() as client:
        with client.stream(
            "POST",
            f"{LLM_SERVICE_URL}/generate-stream",
            json={"prompt": prompt},
            timeout=60,
        ) as resp:
            for chunk in resp.iter_text():
                yield f"data: {chunk}\n\n"
