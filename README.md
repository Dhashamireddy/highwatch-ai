# Highwatch AI – Google Drive RAG Assistant

An AI-powered document question-answering system that connects to Google Drive, extracts information from documents, stores vector embeddings, and answers natural-language questions using Retrieval-Augmented Generation (RAG).
#Demmo Link : https://docs.google.com/forms/d/e/1FAIpQLSctpWKr81sH76_wVko9En3DXYuh7vFScteK9eLx__h31O3Adw/viewform?usp=header
## Features

- Connects to Google Drive using a Google service account.
- Recursively retrieves supported documents from nested folders.
- Supports PDF, TXT, and Google Docs.
- Extracts and cleans document text.
- Splits documents into overlapping text chunks.
- Generates embeddings using Sentence Transformers.
- Stores vectors and document metadata using FAISS.
- Retrieves relevant document chunks using similarity search.
- Generates context-based answers using Google Gemini.
- Returns answers with source document names.
- Provides REST APIs using FastAPI.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Document Source | Google Drive API |
| PDF Extraction | PyMuPDF |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| LLM | Google Gemini |
| API Testing | Swagger UI, Pytest |

## Project Structure

```text
rag-gdrive/
│
├── app/
│   ├── connectors/
│   │   └── google_drive.py
│   ├── processing/
│   │   ├── parser.py
│   │   └── chunker.py
│   ├── embedding/
│   │   └── model.py
│   ├── search/
│   │   └── vector_store.py
│   ├── services/
│   │   ├── sync_service.py
│   │   └── rag_service.py
│   ├── config.py
│   └── main.py
│
├── tests/
│   └── test_chunker.py
│
├── data/
├── requirements.txt
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd rag-gdrive
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example`.

Configure:

```env
GOOGLE_APPLICATION_CREDENTIALS=service_account.json
DRIVE_FOLDER_ID=YOUR_GOOGLE_DRIVE_FOLDER_ID

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.5-flash-lite
```

### 5. Configure Google Drive

- Enable Google Drive API in Google Cloud Console.
- Create a service account and download its JSON credentials.
- Place the credentials file in the project root.
- Share the Google Drive folder with the service account email.

### 6. Start the application

```bash
uvicorn app.main:app --reload
```

The application runs at:

`http://127.0.0.1:8000`

Swagger API documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check application status |
| GET | `/health` | Health check |
| POST | `/sync-drive`
