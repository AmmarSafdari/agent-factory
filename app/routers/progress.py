from fastapi import APIRouter
from app.db import get_db
from app.models import ProgressEntry, ProgressUpdate

router = APIRouter(prefix="/progress", tags=["progress"])


@router.get("", response_model=list[ProgressEntry])
async def get_progress(user: str = "default"):
    db = await get_db()
    cursor = await db.execute(
        "SELECT lesson, completed, score, updated_at FROM progress WHERE user = ?",
        (user,),
    )
    rows = await cursor.fetchall()
    await db.close()
    return [
        ProgressEntry(
            lesson=r["lesson"],
            completed=bool(r["completed"]),
            score=r["score"],
            updated_at=r["updated_at"],
        )
        for r in rows
    ]


@router.post("/{lesson}", response_model=ProgressEntry)
async def update_progress(lesson: str, body: ProgressUpdate, user: str = "default"):
    db = await get_db()
    await db.execute(
        """INSERT INTO progress (user, lesson, completed, score)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(user, lesson)
           DO UPDATE SET completed = excluded.completed,
                         score = excluded.score,
                         updated_at = datetime('now')""",
        (user, lesson, body.completed, body.score),
    )
    await db.commit()
    cursor = await db.execute(
        "SELECT lesson, completed, score, updated_at FROM progress WHERE user = ? AND lesson = ?",
        (user, lesson),
    )
    row = await cursor.fetchone()
    await db.close()
    return ProgressEntry(
        lesson=row["lesson"],
        completed=bool(row["completed"]),
        score=row["score"],
        updated_at=row["updated_at"],
    )
