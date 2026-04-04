"""
Sample script to test document ingestion via the API.
Usage: python scripts/ingest_sample.py --file path/to/doc.pdf
"""
import argparse
import httpx

GATEWAY_URL = "http://localhost:8000"

def ingest(file_path: str, token: str):
    with open(file_path, "rb") as f:
        content_type = "application/pdf" if file_path.endswith(".pdf") else "text/plain"
        resp = httpx.post(
            f"{GATEWAY_URL}/api/v1/documents/upload",
            files={"file": (file_path, f, content_type)},
            headers={"Authorization": f"Bearer {token}"},
            timeout=60
        )
    print(resp.json())

def ask(query: str, token: str):
    resp = httpx.post(
        f"{GATEWAY_URL}/api/v1/query/ask",
        json={"query": query},
        headers={"Authorization": f"Bearer {token}"},
        timeout=60
    )
    print(resp.json())

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", help="Path to document to ingest")
    parser.add_argument("--query", help="Question to ask")
    parser.add_argument("--token", default="", help="JWT token")
    args = parser.parse_args()

    if args.file:
        ingest(args.file, args.token)
    if args.query:
        ask(args.query, args.token)
