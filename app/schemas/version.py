"""Pydantic schemas for document versions."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# Request schemas
class VersionCreate(BaseModel):
    """Schema for creating a new version snapshot."""

    summary: Optional[str] = Field(None, max_length=1000, description="Version summary")


# Response schemas
class VersionBase(BaseModel):
    """Base version schema."""

    id: str
    document_id: str
    version_index: int
    created_at: datetime
    summary: Optional[str] = None

    model_config = {"from_attributes": True}


class VersionListItem(VersionBase):
    """Version schema for list responses."""

    pass


class VersionDetail(VersionBase):
    """Detailed version schema with full content."""

    title: str
    content: str
