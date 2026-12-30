from fastapi import APIRouter, HTTPException

from app.schemas.manager_interview import ManagerInterviewRequest
from app.services.manager_interview_service import (
    manager_interview_service,
)

router = APIRouter()


@router.post("/manager")
async def generate_manager_questions(request: ManagerInterviewRequest):
    try:
        result = await manager_interview_service.generate_questions(
            request
        )
        return {"success": True, "data": result}

    except Exception as e:
        print(f"Manager interview error: {type(e).__name__}")
        raise HTTPException(
            status_code=502,
            detail="Manager question generation failed. Please try again.",
        ) from e