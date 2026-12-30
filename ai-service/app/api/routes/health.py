from fastapi import APIRouter
from datetime import datetime, timezone

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "success": True,
        "message": "InterviewAI AI Service is running",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }