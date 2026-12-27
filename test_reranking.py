
from app.services.retrieval import retrieve_relevant_chunks
from app.services.reranking import rerank_chunks


def main():

    # Step 1: Define a test question
    query = "What is the Schwarzschild solution?"

    print("\nUser Question:")
    print(query)

    # Step 2: Retrieve relevant chunks from Qdrant
    print("\nRetrieving relevant information...")

    retrieved_chunks = retrieve_relevant_chunks(
        query=query,
        top_k=5
    )

    print(f"Retrieved {len(retrieved_chunks)} chunks.")

    if not retrieved_chunks:
        print("No relevant chunks found.")
        return

    # Step 3: Rerank the retrieved chunks
    print("\nReranking chunks using Gemini...")

    reranked_chunks = rerank_chunks(
        query=query,
        chunks=retrieved_chunks,
        top_n=3
    )

    # Step 4: Display reranked results
    print("\n" + "=" * 60)
    print("RERANKED RESULTS")
    print("=" * 60)

    for index, chunk in enumerate(reranked_chunks, start=1):

        print(f"\nResult {index}")
        print(f"Source: {chunk.get('source', 'Unknown')}")
        print(f"Chunk Index: {chunk.get('chunk_index', 'N/A')}")
        print(f"Text: {chunk.get('text', '')}")

    print("\n" + "=" * 60)
    print("RERANKING TEST COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()
