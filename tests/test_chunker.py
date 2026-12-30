
from app.processing.chunker import chunk_text


def test_chunk_text_returns_multiple_chunks():
    text = "This is a sample document. " * 100

    chunks = chunk_text(text, chunk_size=500, overlap=100)

    assert len(chunks) > 1


def test_chunk_text_empty_input():
    chunks = chunk_text("")

    assert chunks == []


def test_chunk_text_invalid_overlap():
    text = "Sample text"

    try:
        chunk_text(text, chunk_size=100, overlap=100)
        assert False
    except ValueError:
        assert True


def test_chunk_text_invalid_chunk_size():
    try:
        chunk_text("Sample text", chunk_size=0)
        assert False
    except ValueError:
        assert True
