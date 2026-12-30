from pydantic import BaseModel, Field

from app.schemas.resume import ResumeAnalysis


class TechnicalInterviewRequest(BaseModel):
    resume: ResumeAnalysis
    job_description: str = Field(min_length=20, max_length=20000)


class TechnicalQuestion(BaseModel):
    question: str
    topic: str
    difficulty: str


class TechnicalInterviewResult(BaseModel):
    questions: list[TechnicalQuestion] = Field(
        min_length=10,
        max_length=10,
    )