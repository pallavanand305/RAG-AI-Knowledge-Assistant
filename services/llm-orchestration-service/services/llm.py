import json
import os
from typing import Generator

import httpx

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")  # openai | ollama
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")


def generate(prompt: str, max_tokens: int = 512, temperature: float = 0.7) -> str:
    if LLM_PROVIDER == "openai":
        return _openai_generate(prompt, max_tokens, temperature)
    return _ollama_generate(prompt, max_tokens, temperature)


def generate_stream(
    prompt: str, max_tokens: int = 512, temperature: float = 0.7
) -> Generator:
    if LLM_PROVIDER == "openai":
        yield from _openai_stream(prompt, max_tokens, temperature)
    else:
        yield from _ollama_stream(prompt, max_tokens, temperature)


def _openai_generate(prompt: str, max_tokens: int, temperature: float) -> str:
    from openai import OpenAI

    client = OpenAI(api_key=OPENAI_API_KEY)
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""


def _openai_stream(
    prompt: str, max_tokens: int, temperature: float
) -> Generator:
    from openai import OpenAI

    client = OpenAI(api_key=OPENAI_API_KEY)
    stream = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens,
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content or ""
        if delta:
            yield delta


def _ollama_generate(prompt: str, max_tokens: int, temperature: float) -> str:  # noqa: ARG001
    resp = httpx.post(
        f"{OLLAMA_BASE_URL}/api/generate",
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=120,
    )
    return resp.json().get("response", "")


def _ollama_stream(
    prompt: str, max_tokens: int, temperature: float  # noqa: ARG001
) -> Generator:
    with httpx.Client() as client:
        with client.stream(
            "POST",
            f"{OLLAMA_BASE_URL}/api/generate",
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": True},
            timeout=120,
        ) as resp:
            for line in resp.iter_lines():
                if line:
                    data = json.loads(line)
                    yield data.get("response", "")
