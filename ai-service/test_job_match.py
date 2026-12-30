import asyncio

from app.schemas.job_match import JobMatchRequest
from app.schemas.resume import ResumeAnalysis, ResumeProject
from app.services.job_match_service import job_match_service


async def main():
    request = JobMatchRequest(
        resume=ResumeAnalysis(
            skills=["Python", "FastAPI", "PostgreSQL"],
            projects=[
                ResumeProject(
                    name="InterviewAI",
                    description="An AI-powered mock interview platform",
                    technologies=["Python", "FastAPI"],
                )
            ],
        ),
        job_description=(
            "We are hiring a backend developer with experience "
            "in Python, FastAPI, PostgreSQL, and Docker."
        ),
    )

    result = await job_match_service.match(request)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
