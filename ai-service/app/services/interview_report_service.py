
from app.schemas.interview_report import AgentReport, InterviewReport
from app.services.interview_session_service import get_session


def generate_interview_report(session_id: str) -> InterviewReport:
    session = get_session(session_id)

    evaluated_answers = [
        answer
        for answer in session.answers
        if answer.evaluation is not None
    ]

    total_answers = len(session.answers)
    evaluated_count = len(evaluated_answers)
    pending_count = total_answers - evaluated_count

    evaluation_progress = (
        round((evaluated_count / total_answers) * 100, 2)
        if total_answers > 0
        else 0.0
    )

    scores = [
        answer.evaluation.score
        for answer in evaluated_answers
    ]

    highest_score = max(scores) if scores else None
    lowest_score = min(scores) if scores else None

    agent_scores = {}

    for agent in ["hr", "technical", "manager"]:
        agent_evaluations = [
            answer.evaluation
            for answer in evaluated_answers
            if session.questions[answer.question_index].agent == agent
        ]

        agent_scores[agent] = AgentReport(
            evaluated_count=len(agent_evaluations),
            average_score=(
                round(
                    sum(e.score for e in agent_evaluations)
                    / len(agent_evaluations),
                    2,
                )
                if agent_evaluations
                else None
            ),
        )

    # Calculate strongest and weakest categories
    scored_agents = {
        agent: report.average_score
        for agent, report in agent_scores.items()
        if report.average_score is not None
    }

    strongest_category = (
        max(scored_agents, key=scored_agents.get)
        if scored_agents
        else None
    )

    weakest_category = (
        min(scored_agents, key=scored_agents.get)
        if scored_agents
        else None
    )

    strengths = [
        strength
        for answer in evaluated_answers
        for strength in answer.evaluation.strengths
    ]

    improvements = [
        improvement
        for answer in evaluated_answers
        for improvement in answer.evaluation.improvements
    ]

    return InterviewReport(
        session_id=session.session_id,
        total_questions=len(session.questions),
        answered_count=total_answers,
        evaluated_count=evaluated_count,
        pending_count=pending_count,
        evaluation_progress=evaluation_progress,
        evaluation_complete=(
            total_answers > 0 and pending_count == 0
        ),
        overall_average_score=(
            round(sum(scores) / len(scores), 2)
            if scores
            else None
        ),
        highest_score=highest_score,
        lowest_score=lowest_score,
        agent_scores=agent_scores,
        strongest_category=strongest_category,
        weakest_category=weakest_category,
        strengths=strengths,
        improvements=improvements,
    )
