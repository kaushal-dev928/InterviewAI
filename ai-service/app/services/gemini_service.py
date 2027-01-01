
import traceback

from google import genai
from google.genai import types

from app.core.config import settings


class GeminiService:

    EMBEDDING_MODEL = "gemini-embedding-001"
    EMBEDDING_DIMENSIONS = 768

    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is missing in environment variables")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    async def generate_response(self, prompt: str) -> str:
        try:
            response = await self.client.aio.models.generate_content(
                model=self.model,
                contents=prompt
            )

            if not response.text:
                raise ValueError("Gemini returned an empty response")

            return response.text

        except Exception:
            traceback.print_exc()
            raise

    async def embed_texts(
        self,
        texts: list[str],
        task_type: str = "RETRIEVAL_DOCUMENT"
    ) -> list[list[float]]:
        """
        Generate embeddings for multiple text chunks.
        """

        if not texts:
            raise ValueError("Texts list cannot be empty")

        if any(not text.strip() for text in texts):
            raise ValueError("Texts cannot contain empty values")

        try:
            response = await self.client.aio.models.embed_content(
                model=self.EMBEDDING_MODEL,
                contents=texts,
                config=types.EmbedContentConfig(
                    task_type=task_type,
                    output_dimensionality=self.EMBEDDING_DIMENSIONS
                )
            )

            if not response.embeddings:
                raise ValueError("Gemini returned no embeddings")

            if len(response.embeddings) != len(texts):
                raise ValueError("Embedding count does not match input count")

            return [
                embedding.values
                for embedding in response.embeddings
            ]

        except Exception:
            traceback.print_exc()
            raise


gemini_service = GeminiService()
