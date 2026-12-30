from pydantic import BaseModel, Field

from app.schemas.resume import ResumeAnalysis


class ManagerInterviewRequest(BaseModel):
    resume: ResumeAnalysis
    job_description: str = Field(min_length=20, max_length=20000)


class ManagerQuestion(BaseModel):
    question: str
    competency: str


class ManagerInterviewResult(BaseModel):
    questions: list[ManagerQuestion] = Field(
        min_length=10,
        max_length=10,
    )