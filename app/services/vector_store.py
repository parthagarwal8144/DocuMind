from pathlib import Path
from uuid import uuid5, NAMESPACE_URL

from qdrant_client import QdrantClient, models


# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Local database storage
QDRANT_PATH = PROJECT_ROOT / "qdrant_storage"

# Collection configuration
COLLECTION_NAME = "documents"
VECTOR_SIZE = 768


# Initialize Qdrant local database
client = QdrantClient(path=str(QDRANT_PATH))


def create_collection():
    """Create the document collection if it doesn't exist."""

    if not client.collection_exists(COLLECTION_NAME):
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=VECTOR_SIZE,
                distance=models.Distance.COSINE,
            ),
        )

        print("Collection created successfully!")

    else:
        print("Collection already exists!")

def document_exists(file_hash: str) -> bool:
    """Check whether a PDF with this hash already exists in Qdrant."""

    points, _ = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="file_hash",
                    match=models.MatchValue(value=file_hash)
                )
            ]
        ),
        limit=1,
        with_payload=False,
        with_vectors=False
    )

    return len(points) > 0

def list_documents() -> list[dict]:    
    """Return a list of unique uploaded documents."""

    documents = {}

    points, next_offset = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=1000,
        with_payload=True,
        with_vectors=False
    )

    while True:
        for point in points:
            payload = point.payload or {}

            source = payload.get("source")
            file_hash = payload.get("file_hash")

            if source and file_hash:
                documents[file_hash] = {
                    "filename": source,
                    "file_hash": file_hash
                }

        if next_offset is None:
            break

        points, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            offset=next_offset,
            limit=1000,
            with_payload=True,
            with_vectors=False
        )

    return list(documents.values())

def delete_document(file_hash: str) -> None:
    """Delete all chunks belonging to a specific PDF."""

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="file_hash",
                        match=models.MatchValue(value=file_hash)
                    )
                ]
            )
        ),
        wait=True
    )

    print(f"Deleted document with hash: {file_hash}")




def store_embeddings(
    chunks: list[str],
    embeddings: list[list[float]],
    source_name: str = "unknown",
    file_hash: str = ""
) -> list[str]:
    """
    Store document chunks and embeddings in Qdrant.
    Existing chunks from the same source are replaced.
    """

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks and embeddings must be equal."
        )

    points = []

    # Validate embeddings and prepare points
    for index, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):

        if len(embedding) != VECTOR_SIZE:
            raise ValueError(
                f"Embedding {index} has {len(embedding)} dimensions. "
                f"Expected {VECTOR_SIZE}."
            )

        # Generate a predictable ID
        point_id = str(
            uuid5(NAMESPACE_URL, f"{source_name}:{index}")
        )

        point = models.PointStruct(
            id=point_id,
            vector=embedding,
                payload={
                    "text": chunk,
                    "chunk_index": index,
                    "source": source_name,
                    "file_hash": file_hash
                }
        )

        points.append(point)

    if not points:
        return []

    # Delete previously stored chunks from this source
    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=models.FilterSelector(
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="source",
                        match=models.MatchValue(value=source_name)
                    )
                ]
            )
        ),
        wait=True
    )

    # Store the new chunks
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points,
        wait=True
    )

    print(
        f"Successfully stored {len(points)} embeddings "
        f"for {source_name}!"
    )

    return [point.id for point in points]




if __name__ == "__main__":
    try:
        create_collection()
        print("Qdrant local database is ready!")

    finally:
        client.close()