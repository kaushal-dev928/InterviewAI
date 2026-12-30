from pydantic import BaseModel, Field

from app.schemas.resume import ResumeAnalysis


class JobMatchRequest(BaseModel):
    resume: ResumeAnalysis
    job_description: str = Field(min_length=20, max_length=20000)


class JobMatchResult(BaseModel):
    matching_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
    relevant_projects: list[str] = Field(default_factory=list)
    summary: str
