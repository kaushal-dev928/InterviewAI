import pytest

from app.services.interview_session_service import (
    create_session,
    submit_answer,
)
from app.schemas.interview_session import SessionQuestion


def get_questions():
    return [
        SessionQuestion(
            question="Tell me about yourself.",
            agent="hr",
        ),
        SessionQuestion(
            question="What is FastAPI?",
            agent="technical",
        ),
    ]


def test_create_session_success():
    session = create_session(get_questions())

    assert session.session_id
    assert len(session.questions) == 2
    assert session.current_index == 0
    assert session.answers == []


def test_create_session_without_questions():
    with pytest.raises(ValueError, match="At least one question is required."):
        create_session([])


def test_submit_answer_success():
    session = create_session(get_questions())

    next_question = submit_answer(
        session,
        "I am an Electronics and Telecommunication graduate."
    )

    assert len(session.answers) == 1
    assert session.current_index == 1
    assert next_question.question == "What is FastAPI?"


def test_submit_empty_answer():
    session = create_session(get_questions())

    with pytest.raises(ValueError, match="Answer cannot be empty."):
        submit_answer(session, "   ")


def test_submit_last_answer_completes_session():
    session = create_session(get_questions())

    submit_answer(session, "My introduction.")
    next_question = submit_answer(session, "FastAPI is a Python framework.")

    assert next_question is None
    assert session.status == "completed"
    assert session.current_index == 2
    assert len(session.answers) == 2


def test_submit_answer_after_completion():
    session = create_session(get_questions())

    submit_answer(session, "My introduction.")
    submit_answer(session, "FastAPI answer.")

    with pytest.raises(
        ValueError,
        match="Interview session is already completed."
    ):
        submit_answer(session, "Another answer.")

from unittest.mock import MagicMock

from app.services import interview_session_service


def test_save_session(monkeypatch):
    session = create_session(get_questions())

    mock_conn = MagicMock()
    mock_connect = MagicMock()
    mock_connect.return_value.__enter__.return_value = mock_conn

    monkeypatch.setattr(
        interview_session_service.psycopg,
        "connect",
        mock_connect
    )

    interview_session_service.save_session(session)

    mock_connect.assert_called_once_with(
        interview_session_service.settings.DATABASE_URL
    )
    mock_conn.execute.assert_called_once()


def test_get_session_success(monkeypatch):
    session = create_session(get_questions())

    mock_conn = MagicMock()
    mock_conn.execute.return_value.fetchone.return_value = (
        session.model_dump(mode="json"),
    )

    mock_connect = MagicMock()
    mock_connect.return_value.__enter__.return_value = mock_conn

    monkeypatch.setattr(
        interview_session_service.psycopg,
        "connect",
        mock_connect
    )

    result = interview_session_service.get_session(session.session_id)

    assert result.session_id == session.session_id
    assert len(result.questions) == 2


def test_get_session_not_found(monkeypatch):
    mock_conn = MagicMock()
    mock_conn.execute.return_value.fetchone.return_value = None

    mock_connect = MagicMock()
    mock_connect.return_value.__enter__.return_value = mock_conn

    monkeypatch.setattr(
        interview_session_service.psycopg,
        "connect",
        mock_connect
    )

    with pytest.raises(
        ValueError,
        match="Interview session not found."
    ):
        interview_session_service.get_session("unknown-session")