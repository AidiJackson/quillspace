"""Pydantic schemas for user operations."""

from typing import Any

from pydantic import BaseModel, Field


# Request schemas
class StyleProfileUpdate(BaseModel):
    """Schema for updating user style profile."""

    style_profile: dict[str, Any] = Field(..., description="User's style profile data")


# Response schemas
class CurrentUser(BaseModel):
    """Schema for current user information."""

    user_id: str
    tier: str


class UserInfoResponse(BaseModel):
    """Response schema for user info."""

    user_id: str
    tier: str
    style_profile: dict[str, Any] = Field(default_factory=dict)


class UserSnapshotResponse(BaseModel):
    """Response schema for user snapshot."""

    user_id: str
    style_profile: dict[str, Any]

    model_config = {"from_attributes": True}
