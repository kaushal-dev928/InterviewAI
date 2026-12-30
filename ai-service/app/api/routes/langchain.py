
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.langchain_service import langchain_service

router = APIRouter()


class LangChainRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=10000)


@router.post("/test")
async def test_langchain(request: LangChainRequest):
    try:
        response = await langchain_service.generate_response(
            request.prompt
        )

        return {
            "success": True,
            "message": "LangChain Gemini response generated successfully",
            "data": {
                "response": response
            }
        }

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="LangChain Gemini service failed"
        )
