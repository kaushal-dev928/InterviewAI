
from app.schemas.answer_evaluation import AnswerEvaluation
from app.schemas.interview_session import (
    InterviewSession,
    SessionQuestion,
    SessionAnswer,
)
from app.services import interview_report_service


def test_generate_interview_report(monkeypatch):

    session = InterviewSession(
        session_id="test-session-123",
        questions=[
            SessionQuestion(
                question="Tell me about yourself.",
                agent="hr",
            ),
            SessionQuestion(
                question="What is FastAPI?",
                agent="technical",
            ),
            SessionQuestion(
                question="How do you handle deadlines?",
                agent="manager",
            ),
        ],
        current_index=3,
        status="completed",
        answers=[
            SessionAnswer(
                question_index=0,
                answer="I am an AI engineering fresher.",
                evaluation=AnswerEvaluation(
                    score=8,
                    strengths=["Good introduction"],
                    improvements=["Add more details"],
                    suggested_answer="Improved HR answer",
                ),
            ),
            SessionAnswer(
                question_index=1,
                answer="FastAPI is a Python framework.",
                evaluation=AnswerEvaluation(
                    score=4,
                    strengths=["Basic understanding"],
                    improvements=["Explain more"],
                    suggested_answer="Improved technical answer",
                ),
            ),
            SessionAnswer(
                question_index=2,
                answer="I prioritize my work.",
                evaluation=AnswerEvaluation(
                    score=6,
                    strengths=["Good approach"],
                    improvements=["Give an example"],
                    suggested_answer="Improved manager answer",
                ),
            ),
        ],
    )

    monkeypatch.setattr(
        interview_report_service,
        "get_session",
        lambda session_id: session,
    )

    report = interview_report_service.generate_interview_report(
        "test-session-123"
    )

    assert report.overall_average_score == 6.0

    assert report.agent_scores["hr"].average_score == 8.0
    assert report.agent_scores["technical"].average_score == 4.0
    assert report.agent_scores["manager"].average_score == 6.0

    assert report.strongest_category == "hr"
    assert report.weakest_category == "technical"

    assert report.evaluated_count == 3
    assert report.pending_count == 0
    assert report.evaluation_progress == 100.0
    assert report.evaluation_complete is True


def test_report_without_evaluations(monkeypatch):

    session = InterviewSession(
        session_id="empty-session",
        questions=[
            SessionQuestion(
                question="Tell me about yourself.",
                agent="hr",
            ),
        ],
    )

    monkeypatch.setattr(
        interview_report_service,
        "get_session",
        lambda session_id: session,
    )

    report = interview_report_service.generate_interview_report(
        "empty-session"
    )

    assert report.overall_average_score is None
    assert report.strongest_category is None
    assert report.weakest_category is None
    assert report.evaluated_count == 0
    assert report.pending_count == 0
    assert report.evaluation_progress == 0.0
    assert report.evaluation_complete is False
