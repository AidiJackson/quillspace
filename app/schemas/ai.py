"""Pydantic schemas for AI operations."""

from typing import Any, Literal, Optional

from pydantic import BaseModel, Field


# Request schemas
class RewriteRequest(BaseModel):
    """Request schema for text rewriting."""

    text: str = Field(..., min_length=1)
    instructions: Optional[str] = None
    mode: Optional[str] = None


class ExpandRequest(BaseModel):
    """Request schema for text expansion."""

    text: str = Field(..., min_length=1)
    instructions: Optional[str] = None


class ShortenRequest(BaseModel):
    """Request schema for text shortening."""

    text: str = Field(..., min_length=1)


class OutlineRequest(BaseModel):
    """Request schema for outline generation."""

    text: Optional[str] = None
    goal: Optional[str] = None


class PlanRequest(BaseModel):
    """Request schema for plan generation."""

    goal: str = Field(..., min_length=1)
    context: Optional[str] = None


class ScoreRequest(BaseModel):
    """Request schema for text scoring."""

    text: str = Field(..., min_length=1)


class EditPassRequest(BaseModel):
    """Request schema for edit pass."""

    text: str = Field(..., min_length=1)
    mode: Literal["grammar", "persuasion", "defence", "pitch"] = Field(
        default="grammar",
        description="Edit mode",
    )


# Response schemas
class RewriteResponse(BaseModel):
    """Response schema for text rewriting."""

    original_text: str
    rewritten_text: str
    mode: Optional[str] = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ExpandResponse(BaseModel):
    """Response schema for text expansion."""

    original_text: str
    expanded_text: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class ShortenResponse(BaseModel):
    """Response schema for text shortening."""

    original_text: str
    shortened_text: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class OutlineItem(BaseModel):
    """An item in an outline."""

    level: int
    text: str
    children: list["OutlineItem"] = Field(default_factory=list)


class OutlineResponse(BaseModel):
    """Response schema for outline generation."""

    items: list[OutlineItem]
    metadata: dict[str, Any] = Field(default_factory=dict)


class PlanItem(BaseModel):
    """A step in a plan."""

    step: int
    description: str
    details: Optional[str] = None


class PlanResponse(BaseModel):
    """Response schema for plan generation."""

    goal: str
    steps: list[PlanItem]
    metadata: dict[str, Any] = Field(default_factory=dict)


class ScoreResponse(BaseModel):
    """Response schema for text scoring."""

    clarity: float = Field(..., ge=0, le=100)
    tone: float = Field(..., ge=0, le=100)
    persuasion: float = Field(..., ge=0, le=100)
    overall: float = Field(..., ge=0, le=100)
    metadata: dict[str, Any] = Field(default_factory=dict)


class EditPassResponse(BaseModel):
    """Response schema for edit pass."""

    original_text: str
    edited_text: str
    mode: str
    metadata: dict[str, Any] = Field(default_factory=dict)
