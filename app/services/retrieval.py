from app.services.embeddings import generate_query_embedding
from app.services.vector_store import client, COLLECTION_NAME
from qdrant_client import models


def retrieve_relevant_chunks(
    query: str,
    top_k: int = 5,
    document_hash: str | None = None
) -> list[dict]:

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    query_embedding = generate_query_embedding(query)

    # Filter results when a particular document is selected
    query_filter = None

    if document_hash:
        query_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="file_hash",
                    match=models.MatchValue(value=document_hash)
                )
            ]
        )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        query_filter=query_filter,
        limit=top_k,
        with_payload=True
    ).points

    retrieved_chunks = []

    for result in results:
        payload = result.payload or {}

        retrieved_chunks.append({
            "text": payload.get("text", ""),
            "source": payload.get("source", ""),
            "chunk_index": payload.get("chunk_index"),
            "score": result.score
        })

    return retrieved_chunks