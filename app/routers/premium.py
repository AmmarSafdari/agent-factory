import json
from pathlib import Path
from fastapi import APIRouter, HTTPException, Query
from fastapi import Depends
from app.models import AssessmentRequest, AdaptivePathResponse, AssessmentResponse, UsageResponse, UsageBreakdown
from app.db import get_db
from app.llm import chat
from app.auth import require_pro

router = APIRouter(prefix="/premium", tags=["premium"])
CONTENT_DIR = Path(__file__).resolve().parent.parent.parent / "content"


async def _log_usage(user: str, route: str, usage: dict):
    db = await get_db()
    await db.execute(
        "INSERT INTO llm_usage (user, route, tokens_in, tokens_out, cost_usd) VALUES (?, ?, ?, ?, ?)",
        (user, route, usage["tokens_in"], usage["tokens_out"], usage["cost_usd"]),
    )
    await db.commit()
    await db.close()


@router.post("/adaptive-path", response_model=AdaptivePathResponse)
async def adaptive_path(user: str = Depends(require_pro)):
    # Gather module metadata
    modules = []
    for module_dir in sorted(CONTENT_DIR.iterdir()):
        if not module_dir.is_dir():
            continue
        meta_path = module_dir / "meta.json"
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        lessons = sorted(p.stem for p in module_dir.glob("*.md"))
        modules.append({"slug": module_dir.name, "title": meta["title"], "order": meta["order"], "lessons": lessons})

    # Gather user progress
    db = await get_db()
    rows = await db.execute_fetchall(
        "SELECT lesson, completed, score FROM progress WHERE user = ?", (user,)
    )
    await db.close()
    progress = [{"lesson": r["lesson"], "completed": bool(r["completed"]), "score": r["score"]} for r in rows]

    system = "You are a learning-path advisor. Return ONLY valid JSON: an array of objects with keys module, lesson, reason."
    user_msg = (
        f"Modules: {json.dumps(modules)}\n"
        f"User progress: {json.dumps(progress)}\n"
        "Recommend an ordered learning path for remaining lessons with reasons."
    )

    content, usage = await chat(system, user_msg)
    await _log_usage(user, "adaptive-path", usage)

    try:
        path = json.loads(content)
    except json.JSONDecodeError:
        path = [{"module": "unknown", "lesson": "unknown", "reason": content}]

    return AdaptivePathResponse(path=path, tokens_used=usage["tokens_in"] + usage["tokens_out"])


@router.post("/assessment", response_model=AssessmentResponse)
async def assessment(body: AssessmentRequest, user: str = Depends(require_pro)):
    # Load lesson markdown for context
    lesson_path = None
    for module_dir in CONTENT_DIR.iterdir():
        if not module_dir.is_dir():
            continue
        candidate = module_dir / f"{body.lesson}.md"
        if candidate.exists():
            lesson_path = candidate
            break

    lesson_context = ""
    if lesson_path:
        lesson_context = lesson_path.read_text(encoding="utf-8")

    system = (
        "You are a strict but fair teaching assistant. "
        "Grade the student's answer 0-100 and provide brief feedback. "
        "Return ONLY valid JSON: {\"grade\": <int>, \"feedback\": \"<string>\"}."
    )
    user_msg = (
        f"Lesson context:\n{lesson_context}\n\n"
        f"Question: {body.question}\n"
        f"Student answer: {body.answer}"
    )

    content, usage = await chat(system, user_msg)
    await _log_usage(user, "assessment", usage)

    try:
        result = json.loads(content)
        grade = result["grade"]
        feedback = result["feedback"]
    except (json.JSONDecodeError, KeyError):
        grade = 0
        feedback = content

    return AssessmentResponse(
        grade=grade,
        feedback=feedback,
        tokens_used=usage["tokens_in"] + usage["tokens_out"],
    )


@router.get("/usage", response_model=UsageResponse)
async def usage(user: str = Depends(require_pro)):
    db = await get_db()
    rows = await db.execute_fetchall(
        "SELECT route, SUM(tokens_in) as ti, SUM(tokens_out) as to_, SUM(cost_usd) as cost, COUNT(*) as cnt "
        "FROM llm_usage WHERE user = ? GROUP BY route",
        (user,),
    )
    await db.close()

    breakdown = []
    total_requests = 0
    total_tokens = 0
    total_cost = 0.0
    for r in rows:
        ti, to_, cost, cnt = r["ti"] or 0, r["to_"] or 0, r["cost"] or 0.0, r["cnt"]
        breakdown.append(UsageBreakdown(route=r["route"], requests=cnt, tokens=ti + to_, cost_usd=round(cost, 8)))
        total_requests += cnt
        total_tokens += ti + to_
        total_cost += cost

    return UsageResponse(
        total_requests=total_requests,
        total_tokens=total_tokens,
        total_cost_usd=round(total_cost, 8),
        breakdown=breakdown,
    )
