
from uuid import UUID

from app.services.gemini_service import gemini_service
from app.services.vector_store_service import vector_store_service


class RAGAnswerService:

    async def answer_question(
        self,
        question: str,
        document_id: UUID,
        limit: int = 5
    ) -> dict:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty")

        # Step 1: Generate query embedding
        embeddings = await gemini_service.embed_texts(
            texts=[question.strip()],
            task_type="RETRIEVAL_QUERY"
        )

        # Step 2: Retrieve relevant chunks
        retrieved_chunks = vector_store_service.search_similar_chunks(
            query_embedding=embeddings[0],
            limit=limit,
            document_id=document_id
        )

        if not retrieved_chunks:
            return {
                "question": question,
                "answer": "I could not find relevant information in the document.",
                "sources": []
            }

        # Step 3: Build context
        context = "\n\n".join(
            [
                f"Source: {chunk['source']}\n"
                f"Content: {chunk['content']}"
                for chunk in retrieved_chunks
            ]
        )

        # Step 4: Build grounded prompt
        prompt = f"""
You are an AI resume analysis assistant.

Answer the user's question using ONLY the provided document context.

Rules:
1. Do not invent information.
2. If the answer is not available in the context, clearly say so.
3. Give a clear and concise answer.
4. Do not assume skills or experience that are not mentioned.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

        # Step 5: Generate answer using Gemini
        answer = await gemini_service.generate_response(prompt)

        return {
            "question": question,
            "answer": answer.strip(),
            "sources": [
                {
                    "chunk_index": chunk["chunk_index"],
                    "source": chunk["source"],
                    "distance": chunk["distance"]
                }
                for chunk in retrieved_chunks
            ]
        }


rag_answer_service = RAGAnswerService()
