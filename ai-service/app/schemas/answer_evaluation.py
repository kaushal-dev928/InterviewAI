from pydantic import BaseModel, Field


class AnswerEvaluation(BaseModel):
    score: float = Field(ge=0, le=10)
    strengths: list[str]
    improvements: list[str]
    suggested_answer: str