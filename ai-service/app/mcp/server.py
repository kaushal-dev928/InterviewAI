
import sys
from pathlib import Path
from uuid import UUID

# Add ai-service root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from mcp.server import MCPServer

from app.services.gemini_service import gemini_service
from app.services.vector_store_service import vector_store_service


# Initialize MCP server
mcp = MCPServer("InterviewAI MCP Server")


@mcp.tool()
async def search_resume(
    document_id: str,
    query: str,
    limit: int = 5
) -> dict:
    """
    Search relevant information from an uploaded resume.

    Args:
        document_id: UUID of the uploaded resume.
        query: Information to search for.
        limit: Maximum number of relevant chunks (1-20).
    """

    try:
        parsed_document_id = UUID(document_id)

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        if not 1 <= limit <= 20:
            raise ValueError("Limit must be between 1 and 20")

        # Generate query embedding
        embeddings = await gemini_service.embed_texts(
            texts=[query.strip()],
            task_type="RETRIEVAL_QUERY"
        )

        # Search relevant resume chunks
        results = vector_store_service.search_similar_chunks(
            query_embedding=embeddings[0],
            limit=limit,
            document_id=parsed_document_id
        )

        return {
            "success": True,
            "results": results
        }

    except ValueError as error:
        return {
            "success": False,
            "error": str(error)
        }


if __name__ == "__main__":
    mcp.run()
