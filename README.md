# DocuMind — AI-Powered PDF Question Answering System

**DocuMind** is an AI-powered document assistant that allows users to upload PDF documents, ask questions about their contents, and receive context-aware answers grounded in the uploaded documents.

It uses **Retrieval-Augmented Generation (RAG)** with Google Gemini and Qdrant to retrieve relevant document passages and generate informative answers.

<details>
<summary>Project links</summary>

- **Live Application:** https://documind-elg4.onrender.com/
- **API Documentation:** https://documind-elg4.onrender.com/docs
- **GitHub Repository:** https://github.com/parthagarwal8144/DocuMind

</details>

## Key Features

- **PDF Upload:** Upload and process PDF documents.
- **Text Extraction:** Extract text from PDF files using pypdf.
- **Text Chunking:** Divide extracted content into smaller, manageable chunks.
- **Semantic Embeddings:** Generate vector embeddings using Google Gemini.
- **Vector Storage:** Store document embeddings and metadata in Qdrant.
- **Semantic Search:** Retrieve relevant document passages based on user questions.
- **AI Reranking:** Rerank retrieved passages to improve relevance.
- **Context-Grounded Answers:** Generate answers using the retrieved document context.
- **Source References:** Display source filenames, chunk numbers, and relevant text snippets.
- **Document Management:** List and delete uploaded documents.
- **Duplicate Detection:** Prevent identical PDF files from being uploaded more than once.
- **Mathematical Rendering:** Display formatted mathematical expressions in answers.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python, JavaScript |
| Backend | FastAPI, Uvicorn |
| AI / LLM | Google Gemini API |
| Embedding Model | Gemini Embedding |
| RAG Framework | Custom RAG Pipeline |
| Vector Database | Qdrant |
| PDF Processing | pypdf |
| Frontend | HTML, CSS, JavaScript |
| Dependency Management | uv |
| Version Control | Git, GitHub |
| Deployment | Render |

## System Architecture

DocuMind follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Ingestion Pipeline

1. The user uploads a PDF document.
2. Text is extracted from the PDF.
3. Extracted text is divided into smaller chunks.
4. Gemini generates vector embeddings for each chunk.
5. Embeddings and document metadata are stored in Qdrant.

### Question Answering Pipeline

1. The user submits a question.
2. The question is converted into a vector embedding.
3. Qdrant performs semantic similarity search.
4. Relevant document chunks are retrieved.
5. Gemini reranks the retrieved chunks.
6. The selected chunks are passed to Gemini for answer generation.
7. The frontend displays the generated answer and its source references.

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

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/parthagarwal8144/DocuMind.git
cd DocuMind
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if it is not already installed.

Then run:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root directory and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Important:** Never commit your `.env` file or expose your API key publicly.

### 4. Start the application

Run the FastAPI server:

```bash
uv run uvicorn app.main:app --reload
```

### 5. Access DocuMind

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serve the application homepage |
| GET | `/health` | Check backend health |
| POST | `/upload` | Upload and process a PDF |
| POST | `/ask` | Ask questions about documents |
| GET | `/documents` | Retrieve uploaded document list |
| DELETE | `/documents/{file_hash}` | Delete a document |

## Deployment

DocuMind is deployed on **Render**.

- **Live Application:** https://documind-elg4.onrender.com/
- **API Documentation:** https://documind-elg4.onrender.com/docs

The deployed application provides access to the frontend and backend through the same hosted service.

## Future Improvements

- Improve retrieval accuracy and evaluate answer quality.
- Add support for scanned PDFs using OCR.
- Support additional document formats such as DOCX and TXT.
- Introduce conversation history and multi-turn interactions.
- Implement user authentication and user-specific document storage.
- Improve document-level access control and scalability.

## Author

Developed as an AI-powered document question-answering project using Python, FastAPI, Qdrant and Google Gemini.

**Built with curiosity and a passion for AI engineering.**