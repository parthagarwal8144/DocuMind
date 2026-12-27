
from app.services.retrieval import retrieve_relevant_chunks
from app.services.generation import generate_answer
from app.services.vector_store import client


def main():
    try:
        # Step 1: Ask a question
        question = "What is the Schwarzschild solution?"

        print("\nUser Question:")
        print(question)

        # Step 2: Retrieve relevant document chunks
        print("\nRetrieving relevant information...")

        retrieved_chunks = retrieve_relevant_chunks(
            question,
            top_k=5
        )

        print(f"Retrieved {len(retrieved_chunks)} chunks.")

        # Step 3: Generate an answer using Gemini
        print("\nGenerating answer using Gemini...")

        answer = generate_answer(
            question,
            retrieved_chunks
        )

        # Step 4: Display the final answer
        print("\n" + "=" * 60)
        print("DOCUMIND ANSWER")
        print("=" * 60)

        print(answer)

        print("\n" + "=" * 60)

    finally:
        client.close()


if __name__ == "__main__":
    main()
