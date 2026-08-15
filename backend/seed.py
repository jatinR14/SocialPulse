"""
Seed script: loads data/sample_influencers.json into MongoDB.
Splits into influencers/posts/comments collections. Idempotent, batched.
Usage: python seed.py
"""

import json
from pathlib import Path

from services.db import get_db

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_influencers.json"
BATCH_SIZE = 1000


def compute_tier(followers: int) -> str:
    if followers >= 10_000_000:
        return "Mega"
    if followers >= 1_000_000:
        return "Macro"
    if followers >= 100_000:
        return "Mid"
    return "Micro"


def load_dataset() -> dict:
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def batched_insert(collection, docs: list, label: str) -> None:
    if not docs:
        return
    for i in range(0, len(docs), BATCH_SIZE):
        batch = docs[i:i + BATCH_SIZE]
        collection.insert_many(batch)
        print(f"  {label}: inserted {min(i + BATCH_SIZE, len(docs))}/{len(docs)}")


def seed() -> None:
    data = load_dataset()
    db = get_db()

    influencers_col = db["influencers"]
    posts_col = db["posts"]
    comments_col = db["comments"]

    influencers_col.delete_many({})
    posts_col.delete_many({})
    comments_col.delete_many({})

    influencer_docs = []
    post_docs = []
    comment_docs = []

    for inf in data["influencers"]:
        influencer_docs.append({
            "_id": inf["id"],
            "name": inf["name"],
            "display_name": inf.get("display_name", inf["name"]),
            "handle": inf["handle"],
            "platform": inf["platform"],
            "niche": inf.get("niche"),
            "bio": inf.get("bio"),
            "followers_count": inf["followers_count"],
            "following_count": inf.get("following_count"),
            "posts_count": inf.get("posts_count"),
            "account_age_years": inf.get("account_age_years"),
            "country": inf.get("country"),
            "tier": inf.get("tier") or compute_tier(inf["followers_count"]),
            "trust_worthiness_reference": inf.get("trust_worthiness_reference"),
            "data_source": inf.get("data_source", "flagship_handwritten"),
        })

        for post in inf["posts"]:
            post_docs.append({
                "_id": post["post_id"],
                "influencer_id": inf["id"],
                "caption": post["caption"],
                "posted_at": post["posted_at"],
                "likes": post["likes"],
                "comments_count": len(post["comments"]),
            })

            for comment in post["comments"]:
                comment_docs.append({
                    "_id": comment["comment_id"],
                    "post_id": post["post_id"],
                    "influencer_id": inf["id"],
                    "username": comment["username"],
                    "text": comment["text"],
                })

    print(f"Seeding {len(influencer_docs)} influencers, {len(post_docs)} posts, {len(comment_docs)} comments...")
    batched_insert(influencers_col, influencer_docs, "influencers")
    batched_insert(posts_col, post_docs, "posts")
    batched_insert(comments_col, comment_docs, "comments")

    print(f"\nSeeded {len(influencer_docs)} influencers")
    print(f"Seeded {len(post_docs)} posts")
    print(f"Seeded {len(comment_docs)} comments")
    print("Done.")


if __name__ == "__main__":
    seed()