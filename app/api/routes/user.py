"""User profile and preferences endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user_snapshot import UserSnapshot
from app.schemas.user import CurrentUser, StyleProfileUpdate, UserInfoResponse, UserSnapshotResponse
from app.utils.time import utcnow

router = APIRouter(tags=["user"])


@router.get("/me", response_model=UserInfoResponse)
def get_current_user_info(
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> UserInfoResponse:
    """
    Get current user information including style profile.

    Returns user_id, tier, and style_profile.
    """
    # Get style profile if it exists
    snapshot = db.query(UserSnapshot).filter(UserSnapshot.user_id == current_user.user_id).first()

    return UserInfoResponse(
        user_id=current_user.user_id,
        tier=current_user.tier,
        style_profile=snapshot.style_profile if snapshot else {},
    )


@router.put("/me/style-profile", response_model=UserSnapshotResponse)
def update_style_profile(
    profile_update: StyleProfileUpdate,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> UserSnapshotResponse:
    """
    Update or create the user's style profile.

    If a profile doesn't exist, creates one.
    If it exists, updates it.
    """
    # Try to get existing snapshot
    snapshot = db.query(UserSnapshot).filter(UserSnapshot.user_id == current_user.user_id).first()

    if snapshot:
        # Update existing
        snapshot.style_profile = profile_update.style_profile
        snapshot.updated_at = utcnow()
    else:
        # Create new
        snapshot = UserSnapshot(
            user_id=current_user.user_id,
            style_profile=profile_update.style_profile,
        )
        db.add(snapshot)

    db.commit()
    db.refresh(snapshot)

    return UserSnapshotResponse(
        user_id=snapshot.user_id,
        style_profile=snapshot.style_profile,
    )
