"""Document version management endpoints."""

from typing import Annotated


from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.schemas.document import DocumentDetail
from app.schemas.user import CurrentUser
from app.schemas.version import VersionCreate, VersionDetail, VersionListItem
from app.services import documents as document_service
from app.services import versions as version_service

router = APIRouter(prefix="/documents/{document_id}/versions", tags=["versions"])


@router.post("", response_model=VersionDetail, status_code=status.HTTP_201_CREATED)
def create_version(
    document_id: str,
    version_in: VersionCreate,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> VersionDetail:
    """
    Create a version snapshot of the current document state.

    Automatically increments version_index.
    """
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    version = version_service.create_version(db, document, version_in)
    return VersionDetail.model_validate(version)


@router.get("", response_model=list[VersionListItem])
def list_versions(
    document_id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> list[VersionListItem]:
    """
    List all versions for a document.

    Returns versions ordered by version_index descending (newest first).
    """
    # Verify document ownership
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    versions = version_service.get_versions(db, document_id)
    return [VersionListItem.model_validate(v) for v in versions]


@router.get("/{version_id}", response_model=VersionDetail)
def get_version(
    document_id: str,
    version_id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> VersionDetail:
    """
    Get a specific version by ID.

    Includes full title and content.
    """
    # Verify document ownership
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    version = version_service.get_version(db, version_id, document_id)
    if not version:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Version not found",
        )

    return VersionDetail.model_validate(version)


@router.post("/{version_id}/restore", response_model=DocumentDetail)
def restore_version(
    document_id: str,
    version_id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> DocumentDetail:
    """
    Restore a document to a specific version.

    Creates a snapshot of the current state before restoring.
    """
    # Verify document ownership
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    version = version_service.get_version(db, version_id, document_id)
    if not version:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Version not found",
        )

    restored_document = version_service.restore_version(db, document, version)
    return DocumentDetail.model_validate(restored_document)
