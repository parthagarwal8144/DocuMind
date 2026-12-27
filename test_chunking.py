
from app.services.chunking import chunk_text

# Sample text for testing
text = """
General Relativity describes gravity through the curvature
of four-dimensional spacetime.

The Schwarzschild solution is an exact vacuum solution
of Einstein's field equations.

Black holes are important objects in modern astrophysics.
They provide a testing ground for General Relativity.
"""

# Divide the text into chunks
chunks = chunk_text(
    text,
    chunk_size=100,
    chunk_overlap=20
)

# Display the results
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print(chunk)
