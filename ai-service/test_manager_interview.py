import asyncio

from app.schemas.manager_interview import ManagerInterviewRequest
from app.schemas.resume import ResumeAnalysis, ResumeProject
from app.services.manager_interview_service import (
    manager_interview_service,
)


async def main():
    request = ManagerInterviewRequest(
        resume=ResumeAnalysis(
            skills=["Python", "FastAPI", "PostgreSQL"],
            projects=[
                ResumeProject(
                    name="InterviewAI",
                    description="An AI-powered mock interview platform",
                    technologies=["Python", "FastAPI"],
                )
            ],
            experience=[],
            education=["B.E. Electronics and Telecommunication"],
        ),
        job_description=(
            "We are hiring a junior AI engineer with skills "
            "in Python, FastAPI, and AI application development."
        ),
    )

    result = await manager_interview_service.generate_questions(request)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())