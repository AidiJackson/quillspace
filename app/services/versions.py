"""Document version service layer."""

from typing import Optional


from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.logging import get_logger
from app.models.document import Document
from app.models.document_version import DocumentVersion
from app.schemas.version import VersionCreate
from app.utils.time import utcnow

logger = get_logger(__name__)


def create_version(
    db: Session,
    document: Document,
    version_in: VersionCreate,
) -> DocumentVersion:
    """
    Create a new version snapshot from the current document state.

    Automatically increments version_index.
    """
    # Get the next version index
    max_index = (
        db.query(func.max(DocumentVersion.version_index))
        .filter(DocumentVersion.document_id == document.id)
        .scalar()
    )
    next_index = (max_index or 0) + 1

    # Create version snapshot
    version = DocumentVersion(
        document_id=document.id,
        version_index=next_index,
        title=document.title,
        content=document.content,
        summary=version_in.summary,
    )
    db.add(version)
    db.commit()
    db.refresh(version)
    logger.info(f"Created version {version.id} (index {next_index}) for document {document.id}")
    return version


def get_versions(db: Session, document_id: str) -> list[DocumentVersion]:
    """Get all versions for a document, ordered by version_index descending."""
    return (
        db.query(DocumentVersion)
        .filter(DocumentVersion.document_id == document_id)
        .order_by(DocumentVersion.version_index.desc())
        .all()
    )


def get_version(
    db: Session,
    version_id: str,
    document_id: str,
) -> Optional[DocumentVersion]:
    """Get a specific version by ID."""
    return (
        db.query(DocumentVersion)
        .filter(
            DocumentVersion.id == version_id,
            DocumentVersion.document_id == document_id,
        )
        .first()
    )


def restore_version(
    db: Session,
    document: Document,
    version: DocumentVersion,
) -> Document:
    """
    Restore a document to a specific version.

    Creates a snapshot of the current state before restoring.
    """
    # Create a snapshot of current state before restoring
    current_snapshot = DocumentVersion(
        document_id=document.id,
        version_index=(
            db.query(func.max(DocumentVersion.version_index))
            .filter(DocumentVersion.document_id == document.id)
            .scalar()
            or 0
        )
        + 1,
        title=document.title,
        content=document.content,
        summary=f"Auto-snapshot before restoring to version {version.version_index}",
    )
    db.add(current_snapshot)

    # Restore document to version state
    document.title = version.title
    document.content = version.content
    document.updated_at = utcnow()

    db.commit()
    db.refresh(document)
    logger.info(
        f"Restored document {document.id} to version {version.version_index} "
        f"(created snapshot {current_snapshot.id})"
    )
    return document
