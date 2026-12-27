
from pathlib import Path

from app.services.ingestion import extract_text_from_pdf
from app.services.chunking import chunk_text
from app.services.embeddings import generate_embeddings
from app.services.vector_store import (
    create_collection,
    store_embeddings,
    client
)


# Locate the sample PDF
PROJECT_ROOT = Path(__file__).resolve().parent
PDF_PATH = PROJECT_ROOT / "sample.pdf"


def main():
    try:
        with open(PDF_PATH, "rb") as pdf_file:
            text = extract_text_from_pdf(pdf_file)

        print("Text extracted successfully!")

        chunks = chunk_text(text)
        print(f"Total chunks created: {len(chunks)}")

        embeddings = generate_embeddings(chunks)
        print(f"Total embeddings generated: {len(embeddings)}")

        create_collection()

        point_ids = store_embeddings(
            chunks=chunks,
            embeddings=embeddings,
            source_name=PDF_PATH.name
        )

        print(f"Successfully stored {len(point_ids)} points in Qdrant!")

    finally:
        client.close()

if __name__ == "__main__":
    main()
