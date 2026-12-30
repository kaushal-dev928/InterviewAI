import asyncio

from app.schemas.resume import ResumeAnalysis
from app.workflows.interview_workflow import interview_workflow


async def main():
    resume = ResumeAnalysis(
        skills=["Python", "FastAPI", "PostgreSQL"],
        projects=[
            {
                "name": "InterviewAI",
                "description": "An AI-powered mock interview platform",
                "technologies": ["Python", "FastAPI"],
            }
        ],
        experience=[],
        education=["B.E. Electronics and Telecommunication"],
    )

    result = await interview_workflow.ainvoke(
        {
            "resume": resume,
            "job_description": (
                "We are hiring a junior AI engineer with skills in "
                "Python, FastAPI, and AI application development."
            ),
        }
    )

    for agent in ["hr", "technical", "manager"]:
        questions = result[f"{agent}_result"].questions
        print(f"{agent.upper()}: {len(questions)} questions")


if __name__ == "__main__":
    asyncio.run(main())