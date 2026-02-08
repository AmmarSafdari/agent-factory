"""Freemium tier gating. No passwords — tier is looked up by user identifier."""

from fastapi import HTTPException, Query
from app.db import get_db

TIERS = ("free", "premium", "pro", "team")
FREE_MODULE_LIMIT = 3  # free tier: first 3 modules only


async def get_tier(user: str = Query("default")) -> str:
    db = await get_db()
    cursor = await db.execute(
        "SELECT tier FROM user_tiers WHERE user = ?", (user,)
    )
    row = await cursor.fetchone()
    await db.close()
    return row["tier"] if row else "free"


async def require_pro(user: str = Query("default")) -> str:
    tier = await get_tier(user)
    if tier not in ("pro", "team"):
        raise HTTPException(403, f"Pro or Team tier required. Current tier: {tier}")
    return user


async def set_tier(user: str, tier: str):
    if tier not in TIERS:
        raise HTTPException(400, f"Invalid tier. Must be one of: {TIERS}")
    db = await get_db()
    await db.execute(
        """INSERT INTO user_tiers (user, tier) VALUES (?, ?)
           ON CONFLICT(user) DO UPDATE SET tier = excluded.tier""",
        (user, tier),
    )
    await db.commit()
    await db.close()
