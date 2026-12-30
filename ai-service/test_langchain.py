
import asyncio

from app.services.langchain_service import langchain_service


async def main():
    prompt = """
    You are interviewing a fresher for an AI Engineer role.

    Ask one beginner-level Python technical interview question.
    Do not provide the answer.
    """

    response = await langchain_service.generate_response(prompt)

    print("\n========== INTERVIEWAI RESPONSE ==========\n")
    print(response)
    print("\n==========================================\n")


if __name__ == "__main__":
    asyncio.run(main())
