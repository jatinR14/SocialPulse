from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.health import router as health_router
from routes.db_check import router as db_check_router
from routes.influencers import router as influencers_router
app = FastAPI(title="SocialPulse AI Backend")

# NOTE: Wide-open CORS is fine for local dev / a college demo.
# If this were a real production app we'd restrict allow_origins
# to the actual deployed frontend URL. Flagged here, not "fixed"
# silently, per Constraints.md (explain, don't silently harden/change).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix="/api")
app.include_router(db_check_router, prefix="/api")
app.include_router(influencers_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "SocialPulse AI backend is running."}
