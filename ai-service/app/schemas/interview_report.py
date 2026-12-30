
from pydantic import BaseModel


class AgentReport(BaseModel):
    evaluated_count: int
    average_score: float | None = None


class InterviewReport(BaseModel):
    session_id: str
    total_questions: int
    answered_count: int
    evaluated_count: int

    pending_count: int
    evaluation_progress: float
    evaluation_complete: bool

    overall_average_score: float | None = None
    highest_score: float | None = None
    lowest_score: float | None = None

    agent_scores: dict[str, AgentReport]

    strongest_category: str | None = None
    weakest_category: str | None = None

    strengths: list[str]
    improvements: list[str]
