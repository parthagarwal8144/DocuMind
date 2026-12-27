
from app.services.embeddings import generate_embeddings

# Sample text chunks
chunks = [
    "Black holes have extremely strong gravitational fields.",
    "The Schwarzschild solution describes a non-rotating black hole.",
    "Python is a popular programming language."
]

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Display results
print("Total embeddings generated:", len(embeddings))

for i, embedding in enumerate(embeddings, start=1):
    print(f"\nEmbedding {i}:")
    print("Vector dimensions:", len(embedding))
    print("First 5 values:", embedding[:5])
