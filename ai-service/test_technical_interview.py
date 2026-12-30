import asyncio

from app.schemas.technical_interview import TechnicalInterviewRequest
from app.schemas.resume import ResumeAnalysis, ResumeProject
from app.services.technical_interview_service import (
    technical_interview_service,
)


async def main():
    request = TechnicalInterviewRequest(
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

    result = await technical_interview_service.generate_questions(request)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())