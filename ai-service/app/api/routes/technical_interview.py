from fastapi import APIRouter, HTTPException

from app.schemas.technical_interview import TechnicalInterviewRequest
from app.services.technical_interview_service import (
    technical_interview_service,
)

router = APIRouter()


@router.post("/technical")
async def generate_technical_questions(
    request: TechnicalInterviewRequest,
):
    try:
        result = await technical_interview_service.generate_questions(
            request
        )
        return {"success": True, "data": result}

    except Exception as e:
        print(f"Technical interview error: {type(e).__name__}: {e}")
        raise HTTPException(
            status_code=502,
            detail="Technical question generation failed. Please try again.",
        ) from e