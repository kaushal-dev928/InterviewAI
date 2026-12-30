from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.gemini_service import gemini_service

router = APIRouter()


class GeminiRequest(BaseModel):
    prompt: str = Field(
        min_length=3,
        max_length=10000
    )


@router.post("/test")
async def test_gemini(request: GeminiRequest):

    try:
        response = await gemini_service.generate_response(
            request.prompt
        )

        return {
            "success": True,
            "message": "Gemini response generated successfully",
            "data": {
                "response": response
            }
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Gemini AI service failed to generate a response"
        )