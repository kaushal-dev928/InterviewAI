from fastapi import APIRouter, HTTPException

from app.schemas.job_match import JobMatchRequest
from app.services.job_match_service import job_match_service

router = APIRouter()


@router.post("/match")
async def match_job(request: JobMatchRequest):
    try:
        result = await job_match_service.match(request)

        return {
            "success": True,
            "data": result
        }

    except Exception as e:
        print(f"Job match error: {type(e).__name__}")

        raise HTTPException(
            status_code=502,
            detail="Job matching failed. Please try again."
        )