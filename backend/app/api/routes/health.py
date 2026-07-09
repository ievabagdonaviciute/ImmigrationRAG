"""Health check route.

Used by deployment tooling (Docker, load balancers) and by us during
development to confirm the API process is up and configuration loaded
correctly, before any agent or retrieval logic exists.
"""

from fastapi import APIRouter

from app.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def get_health() -> dict[str, str]:
    settings = get_settings()
    return {
        "status": "ok",
        "app_name": settings.app_name,
        "environment": settings.app_env,
    }
