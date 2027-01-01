
from uuid import UUID

from app.services.rag_service import rag_service
from app.services.gemini_service import gemini_service
from app.services.vector_store_service import vector_store_service


class DocumentIngestionService:

    async def ingest_document(
        self,
        document_id: UUID,
        text: str,
        source: str = "resume"
    ) -> dict:

        if not text or not text.strip():
            raise ValueError("Document text cannot be empty")

        # Step 1: Split document into chunks
        chunks = rag_service.split_text(
            text=text,
            source=source
        )

        # Step 2: Generate embeddings
        chunk_texts = [
            chunk["content"] for chunk in chunks
        ]

        embeddings = await gemini_service.embed_texts(
            texts=chunk_texts,
            task_type="RETRIEVAL_DOCUMENT"
        )

        # Step 3: Store chunks and embeddings
        stored_count = vector_store_service.store_chunks(
            document_id=document_id,
            chunks=chunks,
            embeddings=embeddings
        )

        return {
            "document_id": str(document_id),
            "total_chunks": len(chunks),
            "stored_chunks": stored_count,
            "source": source,
            "status": "success"
        }


document_ingestion_service = DocumentIngestionService()
