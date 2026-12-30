import asyncio

from app.services.resume_analysis_service import resume_analysis_service


async def main():
    sample_resume = """
    Skills: Python, FastAPI, PostgreSQL

    Projects:
    InterviewAI - An AI-powered mock interview platform
    built using Python and FastAPI.

    Experience:
    No work experience listed.

    Education:
    B.E. in Electronics and Telecommunication Engineering.
    """

    result = await resume_analysis_service.analyze(sample_resume)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
