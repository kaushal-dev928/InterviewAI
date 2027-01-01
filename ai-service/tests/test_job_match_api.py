import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.job_match_service import job_match_service


client = TestClient(app)


def get_valid_payload():
    return {
        "resume": {
            "skills": ["Python", "FastAPI", "PostgreSQL"],
            "projects": [
                {
                    "name": "InterviewAI",
                    "description": "AI interview preparation platform",
                    "technologies": ["Python", "FastAPI", "Gemini"]
                }
            ],
            "experience": ["Python Developer Intern"],
            "education": ["B.E. Electronics and Telecommunication"]
        },
        "job_description": (
            "We are looking for an AI Engineer with Python, "
            "FastAPI, PostgreSQL and Generative AI experience."
        )
    }


@pytest.mark.anyio
async def test_job_match_success(monkeypatch):

    async def mock_match(request):
        return {
            "matching_skills": ["Python", "FastAPI"],
            "missing_skills": ["Docker"],
            "relevant_projects": ["InterviewAI"],
            "summary": "Good match for AI Engineer role"
        }

    monkeypatch.setattr(
        job_match_service,
        "match",
        mock_match
    )

    response = client.post(
        "/api/v1/jobs/match",
        json=get_valid_payload()
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert "Python" in response.json()["data"]["matching_skills"]


@pytest.mark.anyio
async def test_job_match_failure(monkeypatch):

    async def mock_match_failure(request):
        raise Exception("Gemini API unavailable")

    monkeypatch.setattr(
        job_match_service,
        "match",
        mock_match_failure
    )

    response = client.post(
        "/api/v1/jobs/match",
        json=get_valid_payload()
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Job matching failed. Please try again."
    )

def test_job_match_invalid_request():

    response = client.post(
        "/api/v1/jobs/match",
        json={
            "resume": {
                "skills": ["Python"],
                "projects": [],
                "experience": [],
                "education": []
            },
            "job_description": "Short JD"
        }
    )

    assert response.status_code == 422