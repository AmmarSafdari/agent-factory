import aiosqlite
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "progress.db"

async def get_db() -> aiosqlite.Connection:
    db = await aiosqlite.connect(DB_PATH)
    db.row_factory = aiosqlite.Row
    return db

async def init_db():
    db = await get_db()
    await db.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            user TEXT NOT NULL,
            lesson TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0,
            score REAL,
            updated_at TEXT NOT NULL DEFAULT (datetime('now')),
            PRIMARY KEY (user, lesson)
        )
    """)
    await db.execute("""
        CREATE TABLE IF NOT EXISTS user_tiers (
            user TEXT PRIMARY KEY,
            tier TEXT NOT NULL DEFAULT 'free'
        )
    """)
    await db.execute("""
        CREATE TABLE IF NOT EXISTS llm_usage (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT NOT NULL,
            route TEXT NOT NULL,
            tokens_in INTEGER NOT NULL,
            tokens_out INTEGER NOT NULL,
            cost_usd REAL NOT NULL,
            created_at TEXT NOT NULL DEFAULT (datetime('now'))
        )
    """)
    await db.commit()
    await db.close()
