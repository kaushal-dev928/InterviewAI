from pydantic import BaseModel, Field

from app.schemas.resume import ResumeAnalysis


class HRInterviewRequest(BaseModel):
    resume: ResumeAnalysis
    job_description: str = Field(min_length=20, max_length=20000)


class HRQuestion(BaseModel):
    question: str
    competency: str


class HRInterviewResult(BaseModel):
    questions: list[HRQuestion] = Field(default_factory=list)