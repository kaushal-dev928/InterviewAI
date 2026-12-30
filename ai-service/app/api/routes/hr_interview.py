from fastapi import APIRouter, HTTPException

from app.schemas.hr_interview import HRInterviewRequest
from app.services.hr_interview_service import hr_interview_service

router = APIRouter()


@router.post("/hr")
async def generate_hr_questions(request: HRInterviewRequest):
    try:
        result = await hr_interview_service.generate_questions(request)
        return {"success": True, "data": result}
    except Exception as e:
        print(f"HR interview error: {type(e).__name__}")
        raise HTTPException(
            status_code=502,
            detail="HR question generation failed. Please try again.",
        )