from fastapi import APIRouter, HTTPException

from app.schemas.manager_interview import ManagerInterviewRequest
from app.workflows.interview_workflow import interview_workflow

router = APIRouter()


@router.post("/workflow")
async def generate_interview_workflow(request: ManagerInterviewRequest):
    try:
        result = await interview_workflow.ainvoke(
            {
                "resume": request.resume,
                "job_description": request.job_description,
            }
        )
        return {"success": True, "data": result}

    except Exception as e:
        print(f"Interview workflow error: {type(e).__name__}")
        raise HTTPException(
            status_code=502,
            detail="Interview workflow failed. Please try again.",
        ) from e