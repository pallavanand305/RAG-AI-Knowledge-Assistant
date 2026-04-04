import os
import sys

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__), "../../services/document-ingestion-service"
    ),
)

from services.chunker import chunk_document  # noqa: E402


def test_chunk_txt_document():
    content = ("This is a test sentence. " * 50).encode("utf-8")
    chunks = chunk_document(content, "text/plain")
    assert len(chunks) > 0
    assert all(isinstance(c, str) for c in chunks)


def test_chunk_respects_size():
    content = ("word " * 1000).encode("utf-8")
    chunks = chunk_document(content, "text/plain")
    for chunk in chunks:
        assert len(chunk) <= 600
