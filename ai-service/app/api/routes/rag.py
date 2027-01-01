from uuid import UUID

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.rag_answer_service import rag_answer_service

router = APIRouter(prefix="/rag", tags=["RAG"])


class RAGQuestionRequest(BaseModel):
    document_id: UUID
    question: str = Field(min_length=1)
    limit: int = Field(default=5, ge=1, le=20)


@router.post("/ask")
async def ask_resume_question(request: RAGQuestionRequest):
    try:
        result = await rag_answer_service.answer_question(
            question=request.question,
            document_id=request.document_id,
            limit=request.limit
        )

        return {
            "success": True,
            "data": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate RAG answer"
        )