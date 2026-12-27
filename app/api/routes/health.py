from fastapi import APIRouter
from sqlalchemy import text

from app.db.redis import check_redis_connection
from app.db.session import engine

router = APIRouter(tags=["health"])


def _check_database() -> bool:
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


@router.get("/health")
def health_check() -> dict:
    db_ok = _check_database()
    redis_ok = check_redis_connection()
    status = "ok" if (db_ok and redis_ok) else "degraded"
    return {
        "status": status,
        "services": {
            "database": "up" if db_ok else "down",
            "redis": "up" if redis_ok else "down",
        },
    }
