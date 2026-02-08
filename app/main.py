from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.db import init_db
from app.routers import content, quiz, progress, dashboard, premium, tiers


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="Agent Factory",
    description="Zero-backend-LLM course platform for AI agent education",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(content.router)
app.include_router(quiz.router)
app.include_router(progress.router)
app.include_router(dashboard.router)
app.include_router(premium.router)
app.include_router(tiers.router)
