from fastapi import APIRouter, Query
from app.auth import get_tier, set_tier

router = APIRouter(prefix="/tiers", tags=["tiers"])


@router.get("")
async def read_tier(user: str = Query("default")):
    tier = await get_tier(user)
    return {"user": user, "tier": tier}


@router.post("/{tier}")
async def update_tier(tier: str, user: str = Query("default")):
    await set_tier(user, tier)
    return {"user": user, "tier": tier}
