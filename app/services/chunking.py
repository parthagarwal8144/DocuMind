
def chunk_text(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 200
) -> list[str]:
    """
    Divide extracted text into smaller overlapping chunks.

    Args:
        text: Extracted text from a document.
        chunk_size: Maximum characters in each chunk.
        chunk_overlap: Characters shared between chunks.

    Returns:
        A list of text chunks.
    """

    if not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative and smaller than chunk size."
        )

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        # Avoid splitting a word at the end of a chunk.
        if end < len(text):
            space_index = text.rfind(" ", start, end)

            if space_index > start:
                end = space_index

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        # Move backwards to create overlap.
        next_start = end - chunk_overlap

        # Start the next chunk at a word boundary.
        next_space = text.find(" ", next_start, end)

        if next_space != -1:
            next_start = next_space + 1

        start = max(next_start, start + 1)

    return chunks
