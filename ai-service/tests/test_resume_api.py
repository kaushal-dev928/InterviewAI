from fastapi.testclient import TestClient

from app.main import app
from app.services.resume_service import resume_service


client = TestClient(app)


def test_extract_resume_success(monkeypatch):
    monkeypatch.setattr(
        resume_service,
        "extract_text_from_pdf",
        lambda file_bytes: "Python FastAPI PostgreSQL"
    )

    response = client.post(
        "/api/v1/resumes/extract",
        files={
            "file": (
                "resume.pdf",
                b"%PDF-1.4 fake pdf content",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["success"] is True
    assert data["data"]["text"] == "Python FastAPI PostgreSQL"


def test_extract_resume_invalid_file():
    response = client.post(
        "/api/v1/resumes/extract",
        files={
            "file": (
                "resume.txt",
                b"This is not a PDF",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Please upload a valid PDF file"


def test_extract_resume_file_too_large():
    large_pdf = b"%PDF-1.4" + (b"A" * (5 * 1024 * 1024))

    response = client.post(
        "/api/v1/resumes/extract",
        files={
            "file": (
                "large_resume.pdf",
                large_pdf,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 413
    assert response.json()["detail"] == "PDF cannot exceed 5 MB"


import pytest

from app.services.resume_analysis_service import resume_analysis_service


@pytest.mark.anyio
async def test_analyze_resume_success(monkeypatch):

    monkeypatch.setattr(
        resume_service,
        "extract_text_from_pdf",
        lambda file_bytes: "Python FastAPI PostgreSQL"
    )

    async def mock_analyze(resume_text):
        return {
            "skills": ["Python", "FastAPI", "PostgreSQL"],
            "summary": "AI engineering fresher"
        }

    monkeypatch.setattr(
        resume_analysis_service,
        "analyze",
        mock_analyze
    )

    response = client.post(
        "/api/v1/resumes/analyze",
        files={
            "file": (
                "resume.pdf",
                b"%PDF-1.4 fake pdf content",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["data"]["skills"] == [
        "Python",
        "FastAPI",
        "PostgreSQL"
    ]


@pytest.mark.anyio
async def test_analyze_resume_failure(monkeypatch):

    monkeypatch.setattr(
        resume_service,
        "extract_text_from_pdf",
        lambda file_bytes: "Python FastAPI PostgreSQL"
    )

    async def mock_analyze_failure(resume_text):
        raise Exception("Gemini API unavailable")

    monkeypatch.setattr(
        resume_analysis_service,
        "analyze",
        mock_analyze_failure
    )

    response = client.post(
        "/api/v1/resumes/analyze",
        files={
            "file": (
                "resume.pdf",
                b"%PDF-1.4 fake pdf content",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Resume analysis failed. Please try again later."
    )