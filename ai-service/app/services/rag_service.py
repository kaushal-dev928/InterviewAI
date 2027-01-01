
from langchain_text_splitters import RecursiveCharacterTextSplitter


class RAGService:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):
        if chunk_size <= 0:
            raise ValueError("Chunk size must be greater than zero")

        if chunk_overlap < 0:
            raise ValueError("Chunk overlap cannot be negative")

        if chunk_overlap >= chunk_size:
            raise ValueError("Chunk overlap must be smaller than chunk size")

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""],
            length_function=len
        )

    
    def split_text(self, text: str, source: str = "unknown") -> list[dict]:
        """
        Split document text and attach metadata to every chunk.
        """

        if not text or not text.strip():
            raise ValueError("Text cannot be empty")

        chunks = self.text_splitter.split_text(text)

        total_chunks = len(chunks)

        return [
            {
                "chunk_id": index,
                "content": chunk.strip(),
                "chunk_index": index,
                "total_chunks": total_chunks,
                "source": source
            }
            for index, chunk in enumerate(chunks)
            if chunk.strip()
        ]


rag_service = RAGService()
