
from app.services.retrieval import retrieve_relevant_chunks
from app.services.vector_store import client


def main():
    try:
        query = "What is the Schwarzschild solution?"

        results = retrieve_relevant_chunks(query, top_k=5)

        print(f"\nUser Query: {query}")
        print(f"Total chunks retrieved: {len(results)}")

        for index, result in enumerate(results, start=1):
            print(f"\nResult {index}")
            print(f"Source: {result['source']}")
            print(f"Chunk Index: {result['chunk_index']}")
            print(f"Similarity Score: {result['score']}")
            print(f"Text: {result['text']}")

    finally:
        client.close()


if __name__ == "__main__":
    main()