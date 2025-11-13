"""Pydantic schemas for request/response validation."""

from app.schemas.ai import (
    EditPassRequest,
    EditPassResponse,
    ExpandRequest,
    ExpandResponse,
    OutlineRequest,
    OutlineResponse,
    PlanRequest,
    PlanResponse,
    RewriteRequest,
    RewriteResponse,
    ScoreRequest,
    ScoreResponse,
    ShortenRequest,
    ShortenResponse,
)
from app.schemas.document import (
    DocumentCreate,
    DocumentDetail,
    DocumentListItem,
    DocumentListResponse,
    DocumentUpdate,
)
from app.schemas.user import CurrentUser, StyleProfileUpdate, UserInfoResponse
from app.schemas.version import VersionCreate, VersionDetail, VersionListItem

__all__ = [
    # Document schemas
    "DocumentCreate",
    "DocumentUpdate",
    "DocumentListItem",
    "DocumentDetail",
    "DocumentListResponse",
    # Version schemas
    "VersionCreate",
    "VersionListItem",
    "VersionDetail",
    # AI schemas
    "RewriteRequest",
    "RewriteResponse",
    "ExpandRequest",
    "ExpandResponse",
    "ShortenRequest",
    "ShortenResponse",
    "OutlineRequest",
    "OutlineResponse",
    "PlanRequest",
    "PlanResponse",
    "ScoreRequest",
    "ScoreResponse",
    "EditPassRequest",
    "EditPassResponse",
    # User schemas
    "CurrentUser",
    "UserInfoResponse",
    "StyleProfileUpdate",
]
