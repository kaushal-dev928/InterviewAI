import pytest

from app.services import answer_evaluation_service


@pytest.mark.anyio
async def test_evaluate_answer_success(monkeypatch):

    async def mock_generate_response(prompt):
        return """
        {
            "score": 8,
            "strengths": ["Clear explanation", "Good technical understanding"],
            "improvements": ["Add practical examples"],
            "suggested_answer": "FastAPI is a Python framework for building APIs."
        }
        """

    monkeypatch.setattr(
        answer_evaluation_service.gemini_service,
        "generate_response",
        mock_generate_response
    )

    result = await answer_evaluation_service.evaluate_answer(
        question="What is FastAPI?",
        answer="FastAPI is a Python framework.",
        agent="technical"
    )

    assert result.score == 8
    assert len(result.strengths) == 2
    assert len(result.improvements) == 1
    assert result.suggested_answer.startswith("FastAPI")


@pytest.mark.anyio
async def test_evaluate_answer_markdown_json(monkeypatch):

    async def mock_generate_response(prompt):
        return """```json
        {
            "score": 7,
            "strengths": ["Relevant answer"],
            "improvements": ["More detail needed"],
            "suggested_answer": "A better answer."
        }
        ```"""

    monkeypatch.setattr(
        answer_evaluation_service.gemini_service,
        "generate_response",
        mock_generate_response
    )

    result = await answer_evaluation_service.evaluate_answer(
        question="What is Python?",
        answer="Python is a programming language.",
        agent="technical"
    )

    assert result.score == 7


@pytest.mark.anyio
async def test_evaluate_answer_invalid_json(monkeypatch):

    async def mock_generate_response(prompt):
        return "This is not valid JSON"

    monkeypatch.setattr(
        answer_evaluation_service.gemini_service,
        "generate_response",
        mock_generate_response
    )

    with pytest.raises(ValueError):
        await answer_evaluation_service.evaluate_answer(
            question="What is Python?",
            answer="Python is a language.",
            agent="technical"
        )


@pytest.mark.anyio
async def test_evaluate_answer_gemini_failure(monkeypatch):

    async def mock_generate_response(prompt):
        raise Exception("Gemini API unavailable")

    monkeypatch.setattr(
        answer_evaluation_service.gemini_service,
        "generate_response",
        mock_generate_response
    )

    with pytest.raises(Exception, match="Gemini API unavailable"):
        await answer_evaluation_service.evaluate_answer(
            question="What is Python?",
            answer="Python is a language.",
            agent="technical"
        )