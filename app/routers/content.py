import json
from pathlib import Path
from fastapi import APIRouter, HTTPException, Query
from app.models import ModuleInfo, LessonContent
from app.auth import get_tier, FREE_MODULE_LIMIT

router = APIRouter(prefix="/content", tags=["content"])
CONTENT_DIR = Path(__file__).resolve().parent.parent.parent / "content"


@router.get("/modules", response_model=list[ModuleInfo])
async def list_modules(user: str = Query("default")):
    tier = await get_tier(user)
    modules = []
    for module_dir in sorted(CONTENT_DIR.iterdir()):
        if not module_dir.is_dir():
            continue
        meta_path = module_dir / "meta.json"
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        lessons = sorted(
            p.stem for p in module_dir.glob("*.md")
        )
        modules.append(ModuleInfo(
            slug=module_dir.name,
            title=meta["title"],
            order=meta["order"],
            description=meta["description"],
            lessons=lessons,
        ))
    modules.sort(key=lambda m: m.order)
    if tier == "free":
        modules = modules[:FREE_MODULE_LIMIT]
    return modules


@router.get("/{module}/{lesson}", response_model=LessonContent)
async def get_lesson(module: str, lesson: str, user: str = Query("default")):
    tier = await get_tier(user)
    # Enforce free-tier module limit
    if tier == "free":
        all_modules = sorted(
            d.name for d in CONTENT_DIR.iterdir()
            if d.is_dir() and (d / "meta.json").exists()
        )
        allowed = set(all_modules[:FREE_MODULE_LIMIT])
        if module not in allowed:
            raise HTTPException(403, "Upgrade to Premium to access this module")
    path = CONTENT_DIR / module / f"{lesson}.md"
    if not path.exists():
        raise HTTPException(404, "Lesson not found")
    return LessonContent(
        module=module,
        lesson=lesson,
        content=path.read_text(encoding="utf-8"),
    )
