from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from services.influencer_service import list_influencers, get_influencer, list_niches

router = APIRouter()


@router.get("/influencers")
def get_influencers(
    search: Optional[str] = Query(None),
    niche: Optional[str] = Query(None),
    tier: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
):
    return list_influencers(search, niche, tier, page, limit)


@router.get("/influencers/niches")
def get_niches():
    return {"niches": list_niches()}


@router.get("/influencers/{influencer_id}")
def get_influencer_by_id(influencer_id: str):
    inf = get_influencer(influencer_id)
    if not inf:
        raise HTTPException(status_code=404, detail=f"Influencer '{influencer_id}' not found")
    return inf