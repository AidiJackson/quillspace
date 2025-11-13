"""API dependencies for dependency injection."""

from typing import Optional

from fastapi import Header
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db
from app.models.user_snapshot import UserSnapshot
from app.schemas.user import CurrentUser
from app.services.ai_engine import AIClient, get_ai_client


def get_current_user(
    x_user_id: Optional[str] = Header(None, alias="X-User-Id"),
    x_user_tier: Optional[str] = Header(None, alias="X-User-Tier"),
) -> CurrentUser:
    """
    Get the current user from request headers.

    This is a simple auth stub that reads user info from headers.
    In production, this would validate JWT tokens or session cookies.

    Headers:
        X-User-Id: User identifier (defaults to "user_demo")
        X-User-Tier: User tier (defaults to settings.DEFAULT_USER_TIER)

    Returns:
        CurrentUser with user_id and tier
    """
    user_id = x_user_id or "user_demo"
    tier = x_user_tier or settings.DEFAULT_USER_TIER

    return CurrentUser(user_id=user_id, tier=tier)


def get_user_style_profile(
    current_user: CurrentUser,
    db: Session,
) -> dict:
    """
    Get the user's style profile from the database.

    Returns an empty dict if no profile exists.
    """
    snapshot = db.query(UserSnapshot).filter(UserSnapshot.user_id == current_user.user_id).first()
    return snapshot.style_profile if snapshot else {}


# Global AI client instance (created once at startup)
_ai_client: Optional[AIClient] = None


def get_ai_client_dependency() -> AIClient:
    """
    Dependency to get the AI client instance.

    This creates a singleton instance on first call.
    """
    global _ai_client
    if _ai_client is None:
        _ai_client = get_ai_client()
    return _ai_client
