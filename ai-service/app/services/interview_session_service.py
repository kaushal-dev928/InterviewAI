from uuid import uuid4

import psycopg
from psycopg.types.json import Jsonb

from app.core.config import settings
from app.schemas.interview_session import (
    InterviewSession,
    SessionQuestion,
    SessionAnswer,
)


def create_session(
    questions: list[SessionQuestion],
) -> InterviewSession:
    if not questions:
        raise ValueError("At least one question is required.")

    return InterviewSession(
        session_id=str(uuid4()),
        questions=questions,
    )


def submit_answer(
    session: InterviewSession,
    answer: str,
) -> SessionQuestion | None:
    if session.status == "completed":
        raise ValueError("Interview session is already completed.")

    if not answer.strip():
        raise ValueError("Answer cannot be empty.")

    session.answers.append(
        SessionAnswer(
            question_index=session.current_index,
            answer=answer.strip(),
        )
    )

    session.current_index += 1

    if session.current_index >= len(session.questions):
        session.status = "completed"
        return None

    return session.questions[session.current_index]


def save_session(session: InterviewSession) -> None:
    with psycopg.connect(settings.DATABASE_URL) as conn:
        conn.execute(
            """
            INSERT INTO interview_sessions (
                session_id,
                session_data
            )
            VALUES (%s, %s)
            ON CONFLICT (session_id)
            DO UPDATE SET
                session_data = EXCLUDED.session_data,
                updated_at = NOW()
            """,
            (
                session.session_id,
                Jsonb(session.model_dump(mode="json")),
            ),
        )


def get_session(session_id: str) -> InterviewSession:
    with psycopg.connect(settings.DATABASE_URL) as conn:
        row = conn.execute(
            """
            SELECT session_data
            FROM interview_sessions
            WHERE session_id::text = %s
            """,
            (session_id,),
        ).fetchone()

    if row is None:
        raise ValueError("Interview session not found.")

    return InterviewSession.model_validate(row[0])