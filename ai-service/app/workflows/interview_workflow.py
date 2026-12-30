from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from app.schemas.hr_interview import HRInterviewRequest, HRInterviewResult
from app.schemas.technical_interview import (
    TechnicalInterviewRequest,
    TechnicalInterviewResult,
)
from app.schemas.manager_interview import (
    ManagerInterviewRequest,
    ManagerInterviewResult,
)
from app.schemas.resume import ResumeAnalysis

from app.services.hr_interview_service import hr_interview_service
from app.services.technical_interview_service import technical_interview_service
from app.services.manager_interview_service import manager_interview_service


class InterviewState(TypedDict, total=False):
    resume: ResumeAnalysis
    job_description: str

    hr_result: HRInterviewResult
    technical_result: TechnicalInterviewResult
    manager_result: ManagerInterviewResult


async def hr_node(state: InterviewState) -> dict:
    request = HRInterviewRequest(
        resume=state["resume"],
        job_description=state["job_description"],
    )
    result = await hr_interview_service.generate_questions(request)
    return {"hr_result": result}


async def technical_node(state: InterviewState) -> dict:
    request = TechnicalInterviewRequest(
        resume=state["resume"],
        job_description=state["job_description"],
    )
    result = await technical_interview_service.generate_questions(request)
    return {"technical_result": result}


async def manager_node(state: InterviewState) -> dict:
    request = ManagerInterviewRequest(
        resume=state["resume"],
        job_description=state["job_description"],
    )
    result = await manager_interview_service.generate_questions(request)
    return {"manager_result": result}


builder = StateGraph(InterviewState)

builder.add_node("hr", hr_node)
builder.add_node("technical", technical_node)
builder.add_node("manager", manager_node)

builder.add_edge(START, "hr")
builder.add_edge("hr", "technical")
builder.add_edge("technical", "manager")
builder.add_edge("manager", END)

interview_workflow = builder.compile()