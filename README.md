# DocuMind — AI-Powered PDF Question Answering System

**DocuMind** is an AI-powered document assistant that enables users to upload PDF documents, ask questions about their contents, and receive context-aware answers grounded in the uploaded information.

Built using **Retrieval-Augmented Generation (RAG)**, Google Gemini, and Qdrant, DocuMind retrieves relevant document passages and uses them to generate informative, context-grounded responses.

<p align="center">
  <a href="https://documind-elg4.onrender.com/"><strong>Live Application</strong></a> •
  <a href="https://documind-elg4.onrender.com/docs"><strong>API Documentation</strong></a> •
  <a href="https://github.com/parthagarwal8144/DocuMind"><strong>GitHub Repository</strong></a>
</p>

---

## Key Features

- **PDF Upload:** Upload and process PDF documents.
- **Text Extraction:** Extract textual content from PDFs using pypdf.
- **Text Chunking:** Divide extracted content into smaller, manageable chunks with overlap.
- **Semantic Embeddings:** Generate vector embeddings using Google's Gemini embedding model.
- **Vector Storage:** Store document embeddings and metadata in Qdrant.
- **Semantic Search:** Retrieve relevant document passages based on user questions.
- **AI Reranking:** Rerank retrieved passages to improve contextual relevance.
- **Context-Grounded Answers:** Generate answers using the retrieved document context.
- **Source References:** Display source filenames, chunk numbers, and relevant text snippets.
- **Document Management:** View, refresh, and delete uploaded documents.
- **Duplicate Detection:** Prevent identical PDF files from being uploaded more than once.
- **Mathematical Rendering:** Display formatted mathematical expressions in AI-generated answers.


## Application Screenshots

### Main Interface

![DocuMind Main Interface](screenshots/Main_Interface.png)

![DocuMind Main Interface - Document Upload](screenshots/Main_Interface1.png)

### AI-Generated Answers

![AI Generated Answer 1](screenshots/AI_Generated_Answer1.png)

![AI Generated Answer 2](screenshots/AI_Generated_Answer2.png)

![AI Generated Answer 3](screenshots/AI_Generated_Answer3.png)

### Source References

![Source Reference 1](screenshots/source_reference1.png)

![Source Reference 2](screenshots/source_reference2.png)


## Technology Stack

| Category | Technologies |
|---|---|
| Programming Languages | Python, JavaScript |
| Backend Framework | FastAPI |
| ASGI Server | Uvicorn |
| Large Language Model | Google Gemini |
| Embedding Model | `gemini-embedding-001` |
| Generation and Reranking Model | `gemini-3.5-flash-lite` |
| RAG Architecture | Custom RAG Pipeline |
| Vector Database | Qdrant |
| PDF Processing | pypdf |
| Frontend | HTML, CSS, JavaScript |
| Mathematical Rendering | MathJax |
| Dependency Management | uv |
| Version Control | Git, GitHub |
| Containerization | Docker |
| Deployment | Render |

## System Architecture

DocuMind follows a Retrieval-Augmented Generation (RAG) architecture that combines semantic search with large language model generation.

### 1. Document Ingestion Pipeline

1. The user uploads a PDF document.
2. PyPDF extracts text from the document.
3. Extracted text is divided into smaller chunks.
4. Gemini generates vector embeddings for each chunk.
5. Qdrant stores the embeddings along with document text and metadata.

### 2. Question Answering Pipeline

1. The user submits a question about an uploaded document.
2. The question is converted into a vector embedding.
3. Qdrant performs semantic similarity search.
4. Relevant document chunks are retrieved.
5. Gemini reranks the retrieved chunks based on their relevance to the question.
6. The selected chunks are passed to Gemini for answer generation.
7. The frontend displays the generated answer and supporting source references.

## How to Use

1. Open the [DocuMind Live Application](https://documind-elg4.onrender.com/).
2. Select and upload a PDF document.
3. Wait for document processing to complete.
4. Select the uploaded document from the document dropdown.
5. Enter a question related to the document.
6. Click **Generate Answer**.
7. Review the AI-generated response and its supporting source references.

Users can also refresh the uploaded document list and delete documents when needed.

## Project Structure

```text
DocuMind/
│
├── app/
│   ├── services/
│   │   ├── ingestion.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retrieval.py
│   │   ├── reranking.py
│   │   └── generation.py
│   │
│   ├── config.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── evaluation/
├── tests/
│
├── .env.example
├── .gitignore
├── Dockerfile
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Local Setup

Follow these steps to run DocuMind locally.

### 1. Clone the Repository

```bash
git clone https://github.com/parthagarwal8144/DocuMind.git

cd DocuMind
```

### 2. Install Dependencies

Install [uv](https://docs.astral.sh/uv/) if it is not already installed.

Install the project dependencies:

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Important:** Never commit your `.env` file or expose your API key publicly. Use environment variables to manage sensitive credentials.

### 4. Start the Application

Run the FastAPI development server:

```bash
uv run uvicorn app.main:app --reload
```

### 5. Access DocuMind Locally

**Application:**

http://127.0.0.1:8000/

**API Documentation:**

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serve the application homepage |
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a PDF |
| POST | `/ask` | Ask questions about uploaded documents |
| GET | `/documents` | Retrieve the uploaded document list |
| DELETE | `/documents/{file_hash}` | Delete a document and its associated vectors |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## Technical Highlights

- Implemented a custom end-to-end Retrieval-Augmented Generation pipeline.
- Used separate embedding task types for document indexing and query processing.
- Applied cosine similarity for semantic retrieval.
- Integrated LLM-based reranking to improve the relevance of retrieved context.
- Used document hashing to detect duplicate PDF uploads.
- Stored document chunks and associated metadata in Qdrant.
- Designed RESTful API endpoints using FastAPI.
- Integrated a frontend with the deployed backend.
- Used environment variables for API credential management.

## Deployment

DocuMind is deployed on **Render**.

- **Live Application:** https://documind-elg4.onrender.com/
- **API Documentation:** https://documind-elg4.onrender.com/docs

The frontend and backend are served through the same deployed application.

## Current Limitations

- Currently supports text-based PDFs; scanned PDFs requiring OCR are not supported.
- Answer quality depends on extracted text quality and the relevance of retrieved chunks.
- User authentication is not currently implemented.
- Documents are not yet isolated by individual user accounts.

## Future Improvements

- Improve retrieval accuracy and evaluate answer quality.
- Add OCR support for scanned PDF documents.
- Support additional document formats such as DOCX and TXT.
- Introduce conversation history and multi-turn interactions.
- Implement user authentication and user-specific document storage.
- Improve document-level access control and scalability.
- Add more comprehensive automated evaluation and testing.

## Author

**Parth Pawar**

Integrated M.Sc. in Physics and Astronomy  
National Institute of Technology, Rourkela

Developed DocuMind to explore practical applications of Large Language Models, Retrieval-Augmented Generation, vector databases, and AI-powered document processing.

**Built with curiosity and a passion for AI engineering.**
