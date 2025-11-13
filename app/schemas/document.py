"""Pydantic schemas for documents."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# Request schemas
class DocumentCreate(BaseModel):
    """Schema for creating a new document."""

    title: str = Field(..., min_length=1, max_length=500)
    content: Optional[str] = Field(default="", description="Initial document content")


class DocumentUpdate(BaseModel):
    """Schema for updating a document."""

    title: Optional[str] = Field(None, min_length=1, max_length=500)
    content: Optional[str] = None
    autosave: bool = Field(
        default=False,
        description="Whether this is an autosave (updates last_saved_at)",
    )


# Response schemas
class DocumentBase(BaseModel):
    """Base document schema with common fields."""

    id: str
    user_id: str
    title: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DocumentListItem(DocumentBase):
    """Document schema for list responses (without content)."""

    pass


class DocumentDetail(DocumentBase):
    """Detailed document schema with full content."""

    content: str
    last_saved_at: datetime


class DocumentListResponse(BaseModel):
    """Paginated list of documents."""

    items: list[DocumentListItem]
    total: int
    limit: int
    offset: int
