from app.schemas.interview_session import SessionQuestion
from app.services.interview_session_service import (
    create_session,
    submit_answer,
)

session = create_session([
    SessionQuestion(question="Tell me about yourself.", agent="hr"),
    SessionQuestion(question="What is FastAPI?", agent="technical"),
])

next_question = submit_answer(session, "I am an AI engineering fresher.")
print("Next question:", next_question.question)
print("Status:", session.status)

next_question = submit_answer(session, "FastAPI is a Python web framework.")
print("Next question:", next_question)
print("Status:", session.status)
print("Answers saved:", len(session.answers))


from app.services.interview_session_service import (
    save_session,
    get_session,
)

save_session(session)
retrieved = get_session(session.session_id)

print("Same session:", retrieved.session_id == session.session_id)
print("Retrieved status:", retrieved.status)
print("Retrieved answers:", len(retrieved.answers))