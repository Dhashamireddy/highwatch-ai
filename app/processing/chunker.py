
import re


def chunk_text(text, chunk_size=500, overlap=100):
    """
    Split text into smaller chunks with overlapping characters.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between 0 and chunk_size")

    # Normalize unnecessary whitespace
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return []

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        # Prefer ending at a word boundary
        if end < text_length:
            space_position = text.rfind(" ", start, end)

            if space_position > start:
                end = space_position

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= text_length:
            break

        next_start = end - overlap

        # Prevent infinite loops
        if next_start <= start:
            next_start = end

        start = next_start

    return chunks
