
import pymupdf


class ResumeService:

    @staticmethod
    def extract_text_from_pdf(file_bytes: bytes) -> str:
        """
        Extract text from an uploaded PDF resume.
        """

        try:
            with pymupdf.open(
                stream=file_bytes,
                filetype="pdf"
            ) as pdf:

                if pdf.is_encrypted:
                    raise ValueError("Password-protected PDFs are not supported")

                if len(pdf) == 0:
                    raise ValueError("PDF contains no pages")

                if len(pdf) > 20:
                    raise ValueError("Resume PDF cannot exceed 20 pages")

                extracted_text = []

                for page in pdf:
                    page_text = page.get_text("text")
                    if page_text.strip():
                        extracted_text.append(page_text.strip())

                resume_text = "\n\n".join(extracted_text)

                if not resume_text.strip():
                    raise ValueError(
                        "No readable text found. Scanned PDFs need OCR support."
                    )

                return resume_text

        except ValueError:
            raise

        except Exception as error:
            raise ValueError("Unable to extract text from PDF") from error


resume_service = ResumeService()
