
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

from app.core.config import settings


class LangChainService:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GEMINI_API_KEY,
            temperature=0.7,
            max_retries=2,
        )

    async def generate_response(self, prompt: str) -> str:
        try:
            messages = [
                SystemMessage(
                    content=(
                        "You are InterviewAI, a professional and "
                        "friendly AI technical interviewer. "
                        "Ask clear, relevant interview questions."
                    )
                ),
                HumanMessage(content=prompt),
            ]

            response = await self.llm.ainvoke(messages)

            if isinstance(response.content, str):
                return response.content

            return "\n".join(
                block["text"]
                for block in response.content
                if isinstance(block, dict) and block.get("type") == "text"
            )

        except Exception as error:
            print(f"LangChain Gemini Error: {error}")
            raise


langchain_service = LangChainService()
