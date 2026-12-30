from app.schemas.answer_evaluation import AnswerEvaluation
from app.services.gemini_service import gemini_service


async def evaluate_answer(
    question: str,
    answer: str,
    agent: str,
) -> AnswerEvaluation:
    prompt = f"""
You are an interview evaluator for a fresher AI Engineer.

Interviewer type: {agent}
Question: {question}
Candidate answer: {answer}

Evaluate the answer based on:
- Relevance to the question
- Clarity and communication
- Technical accuracy, where applicable

Return only a valid JSON object with these fields:
{{
    "score": 0,
    "strengths": ["..."],
    "improvements": ["..."],
    "suggested_answer": "..."
}}

Rules:
- Score must be between 0 and 10.
- Give constructive and specific feedback.
- Keep the suggested answer simple and suitable for a fresher.
- Do not invent experience or achievements.
- Do not include Markdown or code fences.
"""

    response = await gemini_service.generate_response(prompt)

    cleaned = response.strip()

    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        cleaned = "\n".join(lines[1:-1]).strip()

    return AnswerEvaluation.model_validate_json(cleaned)