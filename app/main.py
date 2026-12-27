import hashlib
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File, HTTPException
import os
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.services.ingestion import extract_text_from_pdf
from app.services.chunking import chunk_text
from app.services.embeddings import generate_embeddings
from app.services.vector_store import (
    create_collection,
    store_embeddings,
    document_exists,
    list_documents,
    delete_document
)
from pydantic import BaseModel

from app.services.retrieval import retrieve_relevant_chunks
from app.services.reranking import rerank_chunks
from app.services.generation import generate_answer


# Create the FastAPI application
app = FastAPI(
    title="DocuMind API",
    description="An intelligent document question-answering system using RAG",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:5501",
        "http://localhost:5501",
        "http://192.168.233.244:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class QuestionRequest(BaseModel):
    question: str
    document_hash: str | None = None


# Root endpoint
@app.get("/")
def home():
    frontend_path = Path(__file__).resolve().parent.parent / "frontend"

    return FileResponse(frontend_path / "index.html")


# Health-check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "DocuMind"
    }


# PDF upload endpoint
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    # Validate the uploaded file
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid PDF file."
        )

    try:
        print(f"Processing PDF: {file.filename}")

       # Step 1: Calculate the SHA-256 hash of the PDF
        file_bytes = file.file.read()

        file_hash = hashlib.sha256(file_bytes).hexdigest()

        file.file.seek(0)

        # Step 2: Ensure the Qdrant collection exists
        create_collection()

        # Step 3: Check whether the PDF already exists
        if document_exists(file_hash):
            raise HTTPException(
                status_code=409,
                detail="This PDF has already been uploaded."
            )

        # Step 3: Extract text from PDF
        extracted_text = extract_text_from_pdf(file.file)

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF."
            )

        # Step 2: Divide extracted text into chunks
        chunks = chunk_text(extracted_text)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No text chunks could be generated."
            )

        # Step 3: Generate embeddings
        embeddings = generate_embeddings(chunks)

        if len(embeddings) != len(chunks):
            raise ValueError(
                "The number of embeddings does not match the number of chunks."
            )


        # Step 5: Store chunks and embeddings in Qdrant
        stored_ids = store_embeddings(
            chunks=chunks,
            embeddings=embeddings,
            source_name=os.path.basename(file.filename),
            file_hash=file_hash
        )

        return {
            "message": "PDF uploaded and processed successfully!",
            "filename": file.filename,
            "total_chunks": len(chunks),
            "total_embeddings": len(embeddings),
            "stored_vectors": len(stored_ids)
        }

    except HTTPException:
        raise

    except Exception as error:
        print(f"PDF processing failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing the PDF."
        )

    finally:
        file.file.close()


# Question-answering endpoint
@app.post("/ask")
def ask_question(request: QuestionRequest):

    # Step 1: Get the user's question
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        print(f"User Question: {question}")

        # Step 2: Retrieve relevant chunks from Qdrant
        print("Retrieving relevant information...")

        retrieved_chunks = retrieve_relevant_chunks(
    query=question,
    top_k=5,
    document_hash=request.document_hash
)

        if not retrieved_chunks:
            return {
                "question": question,
                "answer": "I couldn't find relevant information in the uploaded document.",
                "sources": []
            }

        # Step 3: Rerank the retrieved chunks
        print("Reranking retrieved information...")

        reranked_chunks = rerank_chunks(
            query=question,
            chunks=retrieved_chunks,
            top_n=3
        )
        print("\n========== RERANKED CHUNKS ==========")

        for index, chunk in enumerate(reranked_chunks):
            print(f"\nCHUNK {index + 1}:")
            print(chunk.get("text", ""))

        print("\n=====================================")

        # Step 4: Generate the final answer
        print("Generating answer using Gemini...")

        answer = generate_answer(
            question=question,
            retrieved_chunks=reranked_chunks
        )

        # Step 5: Extract source information
        sources = []
        for index, chunk in enumerate(reranked_chunks, start=1):
            sources.append({
                "citation_id": index,
                "filename": chunk.get("source", "Unknown"),
                "chunk_index": chunk.get("chunk_index"),
                "snippet": chunk.get("text", "")[:500]
            })

            

        print("Answer generated successfully!")

        return {
            "question": question,
            "answer": answer,
            "sources": sources,
            "retrieved_chunks": len(retrieved_chunks),
            "used_chunks": len(reranked_chunks)
        }

    except Exception as error:
        print(f"Question answering failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="An error occurred while generating the answer."
        )


# List uploaded documents
@app.get("/documents")
def get_documents():

    try:
        documents = list_documents()

        return {
            "total_documents": len(documents),
            "documents": documents
        }

    except Exception as error:
        print(f"Document listing failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve uploaded documents."
        )


# Delete an uploaded document
@app.delete("/documents/{file_hash}")
def remove_document(file_hash: str):

    try:
        if not document_exists(file_hash):
            raise HTTPException(
                status_code=404,
                detail="Document not found."
            )

        delete_document(file_hash)

        return {
            "message": "Document deleted successfully.",
            "file_hash": file_hash
        }

    except HTTPException:
        raise

    except Exception as error:
        print(f"Document deletion failed: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to delete document."
        )

# Serve frontend static files
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="frontend"
)
