
from google.genai import types

from app.services.embeddings import client


def generate_answer(
    question: str,
    retrieved_chunks: list[dict]
) -> str:
    """
    Generate an answer using the user's question
    and relevant document chunks.

    Args:
        question: The user's question.
        retrieved_chunks: Relevant chunks retrieved from Qdrant.

    Returns:
        A generated answer based on the document context.
    """

    # Validate the user's question
    if not question.strip():
        raise ValueError("Question cannot be empty.")

    # Check whether relevant chunks were retrieved
    if not retrieved_chunks:
        return "I couldn't find relevant information in the uploaded document."

    # Combine retrieved chunks into a single context
    context = "\n\n".join(
        chunk.get("text", "")
        for chunk in retrieved_chunks
        if chunk.get("text", "").strip()
    )

    if not context.strip():
        return "I couldn't find relevant information in the uploaded document."

    # Create the prompt for Gemini
    prompt = f"""
You are DocuMind, an AI document assistant.

Your task is to answer the user's question using
ONLY the information provided in the document context.

Instructions:
1. Give clear, accurate, and well-structured answers.
2. Do not invent information or use outside knowledge.
3. If the answer is not available in the context,
   clearly state that the document does not provide
   enough information.
4. Explain technical concepts in a simple manner
   when appropriate.

Document Context:
{context}

User Question:
{question}

Answer:
"""

    # Generate the answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2
        )
    )

    # Return the generated answer
    answer = response.text

    if not answer:
        return "Unable to generate an answer."

    return answer.strip()
