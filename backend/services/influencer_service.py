import math
import re

from services.db import get_db

DEFAULT_LIMIT = 20
MAX_LIMIT = 100


def list_influencers(search: str | None, niche: str | None, tier: str | None,
                      page: int, limit: int) -> dict:
    db = get_db()
    col = db["influencers"]

    query: dict = {}
    if search:
        safe_search = re.escape(search.strip())
        query["$or"] = [
            {"name": {"$regex": safe_search, "$options": "i"}},
            {"handle": {"$regex": safe_search, "$options": "i"}},
        ]
    if niche:
        query["niche"] = niche
    if tier:
        query["tier"] = tier

    limit = max(1, min(limit, MAX_LIMIT))
    page = max(1, page)
    skip = (page - 1) * limit

    total = col.count_documents(query)
    cursor = (
        col.find(query, {
            "_id": 1, "name": 1, "display_name": 1, "handle": 1,
            "platform": 1, "niche": 1, "followers_count": 1, "tier": 1,
            "data_source": 1,
        })
        .sort("followers_count", -1)
        .skip(skip)
        .limit(limit)
    )

    results = []
    for doc in cursor:
        doc["id"] = doc.pop("_id")
        results.append(doc)

    return {
        "results": results,
        "total": total,
        "page": page,
        "limit": limit,
        "total_pages": math.ceil(total / limit) if total else 0,
    }


def get_influencer(influencer_id: str) -> dict | None:
    db = get_db()
    inf = db["influencers"].find_one({"_id": influencer_id})
    if not inf:
        return None
    inf["id"] = inf.pop("_id")

    posts = list(db["posts"].find({"influencer_id": influencer_id}).sort("posted_at", -1))
    for p in posts:
        p["id"] = p.pop("_id")
    inf["posts"] = posts

    return inf


def list_niches() -> list:
    db = get_db()
    niches = db["influencers"].distinct("niche")
    return sorted([n for n in niches if n])