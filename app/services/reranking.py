
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables
load_dotenv()

# Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the .env file")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def rerank_chunks(
    query: str,
    chunks: list[dict],
    top_n: int = 3
) -> list[dict]:
    """
    Rerank retrieved document chunks according to their relevance
    to the user's question.

    Args:
        query: User's question.
        chunks: Retrieved document chunks.
        top_n: Number of most relevant chunks to return.

    Returns:
        Reranked list of document chunks.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if not chunks:
        return []

    if top_n <= 0:
        raise ValueError("top_n must be greater than zero.")

    # Prepare chunks for Gemini
    chunk_text = ""

    for index, chunk in enumerate(chunks):
        chunk_text += (
            f"\nChunk {index}:\n"
            f"{chunk.get('text', '')}\n"
        )

    # Create reranking prompt
    prompt = f"""
You are a document relevance ranking system.

User Question:
{query}

Retrieved Document Chunks:
{chunk_text}

Task:
Rank the chunks according to how relevant they are
to answering the user's question.

Return ONLY valid JSON in this format:

{{
    "ranked_indices": [2, 0, 3, 1, 4]
}}

Rules:
1. Include each valid chunk index only once.
2. Put the most relevant chunk first.
3. Do not invent new chunk indices.
4. Return only JSON without additional explanation.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json"
            )
        )

        result = json.loads(response.text)

        ranked_indices = result.get("ranked_indices", [])

        # Validate returned indices
        valid_indices = []
        seen = set()

        for index in ranked_indices:
            if (
                isinstance(index, int)
                and 0 <= index < len(chunks)
                and index not in seen
            ):
                valid_indices.append(index)
                seen.add(index)

        # Add any missing chunks in their original order
        for index in range(len(chunks)):
            if index not in seen:
                valid_indices.append(index)

        # Return the top relevant chunks
        reranked_chunks = [
            chunks[index] for index in valid_indices[:top_n]
        ]

        print(
            f"Successfully reranked {len(chunks)} chunks. "
            f"Returning top {len(reranked_chunks)} chunks."
        )

        return reranked_chunks

    except Exception as error:
        print(f"Reranking failed: {error}")
        print("Returning original retrieval results.")

        return chunks[:top_n]
