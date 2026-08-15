from fastapi import APIRouter, HTTPException

from services.db import ping

router = APIRouter()


@router.get("/db-check")
def db_check():
    try:
        ping()
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection failed: {str(e)}",
        )