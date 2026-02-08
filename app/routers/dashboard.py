from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from app.db import get_db

router = APIRouter(tags=["dashboard"])


@router.get("/dashboard", response_class=PlainTextResponse)
async def dashboard(user: str = "default"):
    db = await get_db()
    cursor = await db.execute(
        "SELECT lesson, completed, score, updated_at FROM progress WHERE user = ? ORDER BY lesson",
        (user,),
    )
    rows = await cursor.fetchall()
    await db.close()

    if not rows:
        return "# Dashboard\n\nNo progress recorded yet. Start a lesson to begin!"

    lines = ["# Dashboard", "", f"**User:** {user}", ""]
    completed = sum(1 for r in rows if r["completed"])
    lines.append(f"**Completed:** {completed}/{len(rows)} lessons")
    lines.append("")
    lines.append("| Lesson | Status | Score | Last Updated |")
    lines.append("|--------|--------|-------|--------------|")
    for r in rows:
        status = "Done" if r["completed"] else "In Progress"
        score = f"{r['score']}%" if r["score"] is not None else "—"
        lines.append(f"| {r['lesson']} | {status} | {score} | {r['updated_at']} |")
    return "\n".join(lines)
