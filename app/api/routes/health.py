"""Health check endpoint."""

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter()


@router.get("/health")
def health_check() -> dict:
    """
    Health check endpoint.

    Returns service status and metadata.
    """
    return {
        "status": "ok",
        "service": "quillspace",
        "version": settings.VERSION,
    }
