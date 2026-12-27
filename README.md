# DocuMind — AI-Powered PDF Question Answering System

DocuMind is an AI-powered document assistant that allows users to upload PDF documents and ask questions about their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-aware answers using Google Gemini.

## Features

- Upload and process PDF documents.
- Extract text and split it into manageable chunks.
- Generate vector embeddings using Google Gemini.
- Store and retrieve document embeddings using Qdrant.
- Retrieve relevant document passages using semantic search.
- Rerank retrieved passages to improve relevance.
- Generate answers grounded in the uploaded documents.
- Manage uploaded documents, including listing and deletion.
- Detect duplicate PDF uploads.
- Display source documents and relevant text snippets.
- Render formatted answers and mathematical equations.

## Tech Stack

**Backend**
- Python
- FastAPI
- Uvicorn

**AI and RAG**
- Google Gemini API
- Gemini Embedding Model
- Retrieval-Augmented Generation (RAG)

**Vector Database**
- Qdrant

**PDF Processing**
- pypdf

**Frontend**
- HTML
- CSS
- JavaScript

**Development Tools**
- uv
- Git
- GitHub
- Visual Studio Code

## Project Architecture

The application follows this workflow:

1. User uploads a PDF document.
2. Text is extracted from the PDF.
3. Extracted text is divided into smaller chunks.
4. Gemini generates vector embeddings for the chunks.
5. Embeddings and document metadata are stored in Qdrant.
6. User submits a question.
7. The question is converted into a vector embedding.
8. Qdrant retrieves relevant document chunks.
9. Gemini reranks the retrieved chunks.
10. Gemini generates an answer using the selected document context.
11. The frontend displays the answer and its sources.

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
├── tests/
├── evaluation/
├── .env.example
├── .gitignore
├── Dockerfile
├── pyproject.toml
├── uv.lock
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/parthagarwal8144/DocuMind.git
cd DocuMind
```

### 2. Install dependencies

Install uv if it is not already installed, then run:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never share or commit your `.env` file.

### 4. Run the backend

```bash
uv run uvicorn app.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

### 5. Access the API documentation

Open the following URL:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the frontend

Open `frontend/index.html` using VS Code Live Server.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome endpoint |
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a PDF |
| POST | `/ask` | Ask a question about documents |
| GET | `/documents` | List uploaded documents |
| DELETE | `/documents/{file_hash}` | Delete an uploaded document |

## How It Works

DocuMind uses Retrieval-Augmented Generation (RAG) to connect an AI language model with information retrieved from uploaded PDF documents.

Instead of relying only on the language model's pre-trained knowledge, the system retrieves relevant document passages and provides them as context for answer generation. This helps produce answers grounded in the uploaded content.

## Future Improvements

- Improve retrieval accuracy and answer evaluation.
- Add support for more document formats.
- Improve conversation history and user experience.
- Add authentication and user-specific document storage.
- Deploy the application to a cloud platform.

## Author

Developed as an AI-powered document question-answering project using Python, FastAPI, Qdrant and Google Gemini.