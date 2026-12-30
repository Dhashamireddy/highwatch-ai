
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.services.sync_service import sync_drive
from app.services.rag_service import ask_question


app = FastAPI(
    title="Highwatch AI",
    description="RAG-powered Google Drive Document Assistant",
    version="1.0.0"
)


# Request model for asking questions
class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Highwatch AI",
        "status": "running"
    }


# Health endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Google Drive sync endpoint
@app.post("/sync-drive")
def sync_documents():

    try:
        result = sync_drive()

        return {
            "message": "Google Drive sync completed",
            "result": result
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


# Question answering endpoint
@app.post("/ask")
def ask(request: QuestionRequest):

    try:

        if not request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        result = ask_question(request.question)

        return result

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
