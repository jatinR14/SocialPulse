from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    """
    Simple endpoint to confirm the backend is alive and reachable.
    Used by the frontend to verify connectivity in Step 7.
    """
    return {"status": "ok"}
