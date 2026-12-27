
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables from the .env file
load_dotenv()

# Get the Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from the .env file")


# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert a list of text chunks into numerical embeddings.

    Args:
        texts: List of text chunks.

    Returns:
        List of numerical embedding vectors.
    """

    embeddings = []

    for text in texts:

        if not text.strip():
            continue

        response = client.models.embed_content(
            model="gemini-embedding-001",
            contents=text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=768
            )
        )

        vector = response.embeddings[0].values

        embeddings.append(vector)

    return embeddings

def generate_query_embedding(query: str) -> list[float]:
    """
    Convert a user's question into a numerical embedding.
    """

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=query,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768
        )
    )

    return response.embeddings[0].values

