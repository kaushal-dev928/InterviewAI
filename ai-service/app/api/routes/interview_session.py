from datetime import datetime, timezone
from app.schemas.interview_report import InterviewReport
from app.services.interview_report_service import generate_interview_report
from app.schemas.answer_evaluation import AnswerEvaluation
from app.services.answer_evaluation_service import evaluate_answer
from fastapi import APIRouter, HTTPException, Body, Query

from app.schemas.interview_session import SessionQuestion
from app.services.interview_session_service import (
    create_session,
    save_session,
    get_session,
    submit_answer,
)

from app.schemas.manager_interview import ManagerInterviewRequest
from app.workflows.interview_workflow import interview_workflow

router = APIRouter(
    prefix="/api/v1/interview-sessions",
    tags=["Interview Sessions"],
)


@router.post("/start")
async def start_interview_session(
    questions: list[SessionQuestion],
):
    try:
        session = create_session(questions)
        save_session(session)

        return {
            "success": True,
            "session_id": session.session_id,
            "status": session.status,
            "current_index": session.current_index,
            "total_questions": len(session.questions),
            "current_question": session.questions[0],
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.get("/{session_id}")
async def get_interview_session(session_id: str):
    try:
        session = get_session(session_id)

        return {
            "success": True,
            "data": session,
        }

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.post("/{session_id}/answer")
async def submit_interview_answer(
    session_id: str,
    answer: str = Body(..., embed=True),
):
    try:
        session = get_session(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    try:
        next_question = submit_answer(session, answer)
        save_session(session)

        return {
            "success": True,
            "session_id": session.session_id,
            "status": session.status,
            "current_index": session.current_index,
            "next_question": next_question,
            "answers_saved": len(session.answers),
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/start-from-workflow")
async def start_session_from_workflow(
    request: ManagerInterviewRequest,
):
    try:
        result = await interview_workflow.ainvoke(
            {
                "resume": request.resume,
                "job_description": request.job_description,
            }
        )
    except Exception as e:
        print(f"Interview workflow error: {type(e).__name__}")
        raise HTTPException(
            status_code=502,
            detail="Interview workflow failed. Please try again.",
        ) from e

    questions: list[SessionQuestion] = []

    for q in result["hr_result"].questions:
        questions.append(
            SessionQuestion(question=q.question, agent="hr")
        )

    for q in result["technical_result"].questions:
        questions.append(
            SessionQuestion(question=q.question, agent="technical")
        )

    for q in result["manager_result"].questions:
        questions.append(
            SessionQuestion(question=q.question, agent="manager")
        )

    try:
        session = create_session(questions)
        save_session(session)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {
        "success": True,
        "session_id": session.session_id,
        "status": session.status,
        "current_index": session.current_index,
        "total_questions": len(session.questions),
        "current_question": session.questions[0],
    }

@router.post(
    "/{session_id}/evaluate/{question_index}",
    response_model=AnswerEvaluation,
)
async def evaluate_interview_answer(
    session_id: str,
    question_index: int,
):
    try:
        session = get_session(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    if question_index < 0 or question_index >= len(session.questions):
        raise HTTPException(status_code=400, detail="Invalid question index")

    saved_answer = next(
        (
            item for item in session.answers
            if item.question_index == question_index
        ),
        None,
    )

    if saved_answer is None:
        raise HTTPException(status_code=404, detail="Answer not found")

    question = session.questions[question_index]

    try:
        evaluation = await evaluate_answer(
            question=question.question,
            answer=saved_answer.answer,
            agent=question.agent,
        )
    except Exception as e:
        print(f"Answer evaluation error: {type(e).__name__}: {e}")
        raise HTTPException(
            status_code=502,
            detail="Answer evaluation failed. Please try again.",
        ) from e

    saved_answer.evaluation = evaluation
    saved_answer.evaluated_at = datetime.now(timezone.utc)
    save_session(session)

    return evaluation


@router.get(
    "/{session_id}/report",
    response_model=InterviewReport,
)
async def get_interview_report(session_id: str):
    try:
        return generate_interview_report(session_id)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )


@router.post("/{session_id}/evaluate-all")
async def evaluate_all_answers(
    session_id: str,
    limit: int = Query(default=1, ge=1, le=5),
):
    if not 1 <= limit <= 5:
        raise HTTPException(
            status_code=400,
            detail="Limit must be at least 1 to 5",
        )

    try:
        session = get_session(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    evaluated_count = 0
    skipped_count = 0
    attempted_count = 0
    failed_indexes = []

    for saved_answer in session.answers:
        if saved_answer.evaluation is not None:
            skipped_count += 1
            continue

        if attempted_count >= limit:
            continue

        question = session.questions[saved_answer.question_index]
        attempted_count += 1

        try:
            evaluation = await evaluate_answer(
                question=question.question,
                answer=saved_answer.answer,
                agent=question.agent,
            )
        except Exception as e:
            print(
                f"Evaluation failed at index "
                f"{saved_answer.question_index}: {type(e).__name__}"
            )
            failed_indexes.append(saved_answer.question_index)
            continue

        saved_answer.evaluation = evaluation
        saved_answer.evaluated_at = datetime.now(timezone.utc)

        save_session(session)
        evaluated_count += 1

    # Evaluation progress
    total_answers = len(session.answers)

    total_evaluated = sum(
        1 for answer in session.answers
        if answer.evaluation is not None
    )

    pending_count = total_answers - total_evaluated

    evaluation_progress = (
        round((total_evaluated / total_answers) * 100, 2)
        if total_answers > 0
        else 0
    )

    return {
        "success": len(failed_indexes) == 0,
        "session_id": session.session_id,
        "newly_evaluated": evaluated_count,
        "skipped_count": skipped_count,
        "failed_count": len(failed_indexes),
        "failed_indexes": failed_indexes,
        "total_answers": total_answers,
        "evaluated_count": total_evaluated,
        "pending_count": pending_count,
        "evaluation_progress": evaluation_progress,
        "evaluation_complete": (
            total_answers > 0 and pending_count == 0
        ),
    }




@router.get("/{session_id}/evaluation-history")
async def get_evaluation_history(
    session_id: str,
    agent: str | None = Query(
        default=None,
        description="Filter by interviewer type: hr, technical, manager"
    ),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=50),
    sort_by: str = Query(default="score"),
    order: str = Query(default="desc"),
):
    try:
        session = get_session(session_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    # Validate agent filter
    allowed_agents = {"hr", "technical", "manager"}

    if agent is not None and agent not in allowed_agents:
        raise HTTPException(
            status_code=400,
            detail="Agent must be one of: hr, technical, manager"
        )

    # Validate sorting parameters
    if sort_by != "score":
        raise HTTPException(
            status_code=400,
            detail="sort_by must be: score"
        )

    if order not in {"asc", "desc"}:
        raise HTTPException(
            status_code=400,
            detail="order must be either asc or desc"
        )

    history = []

    for saved_answer in session.answers:

        # Skip answers that are not evaluated
        if saved_answer.evaluation is None:
            continue

        question = session.questions[saved_answer.question_index]

        # Apply agent filter
        if agent is not None and question.agent != agent:
            continue

        history.append({
            "question_index": saved_answer.question_index,
            "agent": question.agent,
            "question": question.question,
            "answer": saved_answer.answer,
            "score": saved_answer.evaluation.score,
            "strengths": saved_answer.evaluation.strengths,
            "improvements": saved_answer.evaluation.improvements,
            "suggested_answer": saved_answer.evaluation.suggested_answer,
            "evaluated_at": saved_answer.evaluated_at,
        })

    # Sort history by score
    history.sort(
        key=lambda item: item["score"],
        reverse=(order == "desc")
    )

    # Total records before pagination
    total_evaluated = len(history)

    # Apply pagination
    paginated_history = history[skip:skip + limit]

    return {
        "session_id": session.session_id,
        "agent_filter": agent,
        "sort_by": sort_by,
        "order": order,
        "total_evaluated": total_evaluated,
        "skip": skip,
        "limit": limit,
        "returned_count": len(paginated_history),
        "has_more": skip + limit < total_evaluated,
        "history": paginated_history,
    }
