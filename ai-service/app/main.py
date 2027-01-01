from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.gemini import router as gemini_router
from app.api.routes.langchain import router as langchain_router
from app.api.routes.resume import router as resume_router
from app.api.routes.job_match import router as job_match_router
from app.api.routes.hr_interview import router as hr_interview_router
from app.api.routes.rag import router as rag_router
from app.api.routes.technical_interview import (
    router as technical_interview_router,
)
from app.api.routes.manager_interview import (
    router as manager_interview_router,
)
from app.api.routes import interview_workflow
from app.api.routes.interview_session import router as session_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered Interview Intelligence Service"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(
    health_router,
    prefix="/api/v1",
    tags=["Health"]
)

app.include_router(
    gemini_router,
    prefix="/api/v1/ai",
    tags=["Gemini AI"]
)

app.include_router(
    langchain_router,
    prefix="/api/v1/ai/langchain",
    tags=["LangChain"]
)

app.include_router(
    resume_router,
    prefix="/api/v1/resumes",
    tags=["Resumes"]
)

app.include_router(
    job_match_router,
    prefix="/api/v1/jobs",
    tags=["Job Matching"]
)

app.include_router(
    hr_interview_router,
    prefix="/api/v1/interviews",
    tags=["Interview Agents"],
)

app.include_router(
    technical_interview_router,
    prefix="/api/v1/interviews",
    tags=["Interview Agents"],
)

app.include_router(
    manager_interview_router,
    prefix="/api/v1/interviews",
    tags=["Interview Agents"],
)

app.include_router(
    interview_workflow.router,
    prefix="/api/v1/interviews",
    tags=["Interview Agents"],
)

app.include_router(
    rag_router,
    prefix="/api/v1",
    tags=["RAG"]
)

app.include_router(session_router)

@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Welcome to InterviewAI AI Service"
    }