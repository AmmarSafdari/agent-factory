import json
from pathlib import Path
from fastapi import APIRouter, HTTPException
from app.models import QuizQuestion, QuizSubmission, QuizResult

router = APIRouter(prefix="/quiz", tags=["quiz"])
QUIZ_DIR = Path(__file__).resolve().parent.parent.parent / "quizzes"


def _load_quiz(lesson: str) -> dict:
    path = QUIZ_DIR / f"{lesson}.json"
    if not path.exists():
        raise HTTPException(404, "Quiz not found")
    return json.loads(path.read_text(encoding="utf-8"))


@router.get("/{lesson}", response_model=list[QuizQuestion])
async def get_quiz(lesson: str):
    data = _load_quiz(lesson)
    return [
        QuizQuestion(id=q["id"], question=q["question"], options=q["options"])
        for q in data["questions"]
    ]


@router.post("/{lesson}/submit", response_model=QuizResult)
async def submit_quiz(lesson: str, submission: QuizSubmission):
    data = _load_quiz(lesson)
    questions = data["questions"]
    details = []
    correct = 0
    for q in questions:
        chosen = submission.answers.get(q["id"])
        is_correct = chosen == q["answer"]
        if is_correct:
            correct += 1
        details.append({
            "id": q["id"],
            "correct": is_correct,
            "expected": q["answer"],
            "chosen": chosen,
        })
    total = len(questions)
    return QuizResult(
        lesson=lesson,
        total=total,
        correct=correct,
        score=round(correct / total * 100, 1) if total else 0,
        details=details,
    )
