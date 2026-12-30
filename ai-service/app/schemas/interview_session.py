
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.answer_evaluation import AnswerEvaluation


class SessionQuestion(BaseModel):
    question: str
    agent: Literal["hr", "technical", "manager"]


class SessionAnswer(BaseModel):
    question_index: int = Field(ge=0)
    answer: str = Field(min_length=1)
    evaluation: AnswerEvaluation | None = None
    evaluated_at: datetime | None = None


class InterviewSession(BaseModel):
    session_id: str
    questions: list[SessionQuestion]
    current_index: int = Field(default=0, ge=0)
    answers: list[SessionAnswer] = Field(default_factory=list)
    status: Literal["in_progress", "completed"] = "in_progress"
