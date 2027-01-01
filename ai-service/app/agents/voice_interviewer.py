from dotenv import load_dotenv

from livekit import agents
from livekit.agents import Agent, AgentServer, AgentSession
from livekit.plugins import google, simli

from app.core.config import settings

load_dotenv()


class Interviewer(Agent):
    def __init__(self):
        super().__init__(
            instructions="""
            You are an AI technical interviewer for InterviewAI.

            Your responsibilities:
            1. Welcome the candidate professionally.
            2. Ask one interview question at a time.
            3. Wait for the candidate's complete answer.
            4. Ask relevant follow-up questions.
            5. Keep your communication natural and professional.
            6. Do not reveal the expected answer immediately.
            7. Keep questions suitable for a fresher.
            8. Speak in simple English.
            """
        )


server = AgentServer()


@server.rtc_session(agent_name="interview-agent")
async def interview_agent(ctx: agents.JobContext):

    session = AgentSession(
        llm=google.realtime.RealtimeModel(
            model="gemini-3.8-live",
            voice="Aoede",
            api_key=settings.GEMINI_API_KEY,
        )
    )

    avatar = simli.AvatarSession(
        simli_config=simli.SimliConfig(
            api_key=settings.SIMLI_API_KEY,
            face_id=settings.SIMLI_FACE_ID,
            max_idle_time=300,
            max_session_length=1800,
        )
    )

    await avatar.start(
        session,
        room=ctx.room,
        livekit_url=settings.LIVEKIT_URL,
        livekit_api_key=settings.LIVEKIT_API_KEY,
        livekit_api_secret=settings.LIVEKIT_API_SECRET,
    )

    await session.start(
        room=ctx.room,
        agent=Interviewer(),
    )

    await session.generate_reply(
        instructions="Welcome the candidate and ask them to introduce themselves."
    )


if __name__ == "__main__":
    agents.cli.run_app(server)