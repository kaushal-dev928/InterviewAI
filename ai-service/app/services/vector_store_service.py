
from uuid import UUID

import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

from app.core.config import settings


class VectorStoreService:

    # Store document chunks and their embeddings in PostgreSQL
    def store_chunks(
        self,
        document_id: UUID,
        chunks: list[dict],
        embeddings: list[list[float]]
    ) -> int:

        if not chunks:
            raise ValueError("Chunks cannot be empty")

        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count mismatch")

        if any(len(embedding) != 768 for embedding in embeddings):
            raise ValueError("Every embedding must have 768 dimensions")

        with psycopg.connect(settings.DATABASE_URL) as conn:
            register_vector(conn)

            for chunk, embedding in zip(chunks, embeddings):
                conn.execute(
                    """
                    INSERT INTO document_chunks (
                        document_id,
                        chunk_index,
                        content,
                        source,
                        embedding
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (document_id, chunk_index)
                    DO UPDATE SET
                        content = EXCLUDED.content,
                        source = EXCLUDED.source,
                        embedding = EXCLUDED.embedding
                    """,
                    (
                        document_id,
                        chunk["chunk_index"],
                        chunk["content"],
                        chunk["source"],
                        Vector(embedding)
                    )
                )

        return len(chunks)

    # Search similar document chunks using vector similarity
    def search_similar_chunks(
        self,
        query_embedding: list[float],
        limit: int = 5,
        document_id: UUID | None = None
    ) -> list[dict]:

        if len(query_embedding) != 768:
            raise ValueError(
                "Query embedding must have 768 dimensions"
            )

        if not 1 <= limit <= 20:
            raise ValueError("Limit must be between 1 and 20")

        with psycopg.connect(settings.DATABASE_URL) as conn:
            register_vector(conn)

            vector = Vector(query_embedding)

            if document_id is not None:
                rows = conn.execute(
                    """
                    SELECT
                        document_id,
                        chunk_index,
                        content,
                        source,
                        embedding <=> %s AS distance
                    FROM document_chunks
                    WHERE document_id = %s
                    ORDER BY embedding <=> %s
                    LIMIT %s
                    """,
                    (
                        vector,
                        document_id,
                        vector,
                        limit
                    )
                ).fetchall()

            else:
                rows = conn.execute(
                    """
                    SELECT
                        document_id,
                        chunk_index,
                        content,
                        source,
                        embedding <=> %s AS distance
                    FROM document_chunks
                    ORDER BY embedding <=> %s
                    LIMIT %s
                    """,
                    (
                        vector,
                        vector,
                        limit
                    )
                ).fetchall()

        return [
            {
                "document_id": str(row[0]),
                "chunk_index": row[1],
                "content": row[2],
                "source": row[3],
                "distance": float(row[4])
            }
            for row in rows
        ]


# Service instance
vector_store_service = VectorStoreService()
