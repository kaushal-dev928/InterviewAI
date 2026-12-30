from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.resume_service import resume_service
from app.services.resume_analysis_service import resume_analysis_service

router = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024


@router.post("/extract")
async def extract_resume(file: UploadFile = File(...)):
    try:
        file_bytes = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="PDF cannot exceed 5 MB")

    if not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Please upload a valid PDF file")

    try:
        resume_text = resume_service.extract_text_from_pdf(file_bytes)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    return {"success": True, "data": {"text": resume_text}}

@router.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    try:
        file_bytes = await file.read(MAX_FILE_SIZE + 1)
    finally:
        await file.close()

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="PDF cannot exceed 5 MB")

    if not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(status_code=400, detail="Please upload a valid PDF file")

    try:
        resume_text = resume_service.extract_text_from_pdf(file_bytes)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    try:
        analysis = await resume_analysis_service.analyze(resume_text)
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Resume analysis failed. Please try again later."
        )

    return {"success": True, "data": analysis}
