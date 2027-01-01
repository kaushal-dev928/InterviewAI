import pymupdf

from app.services.resume_service import resume_service


with pymupdf.open() as pdf:
    page = pdf.new_page()
    page.insert_text((72, 72), "Skills: Python, FastAPI")
    pdf_bytes = pdf.tobytes()

text = resume_service.extract_text_from_pdf(pdf_bytes)
assert "Python" in text
print(text)
