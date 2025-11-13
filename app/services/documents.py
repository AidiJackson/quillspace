"""Document service layer."""

from typing import Optional


from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.logging import get_logger
from app.models.document import Document
from app.schemas.document import DocumentCreate, DocumentUpdate
from app.utils.time import utcnow

logger = get_logger(__name__)


def create_document(db: Session, user_id: str, document_in: DocumentCreate) -> Document:
    """Create a new document for a user."""
    document = Document(
        user_id=user_id,
        title=document_in.title,
        content=document_in.content or "",
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    logger.info(f"Created document {document.id} for user {user_id}")
    return document


def get_document(db: Session, document_id: str, user_id: str) -> Optional[Document]:
    """
    Get a document by ID.

    Only returns the document if it belongs to the specified user.
    """
    return (
        db.query(Document).filter(Document.id == document_id, Document.user_id == user_id).first()
    )


def get_documents(
    db: Session,
    user_id: str,
    limit: int = 20,
    offset: int = 0,
) -> tuple[list[Document], int]:
    """
    Get paginated list of documents for a user.

    Returns:
        Tuple of (documents, total_count)
    """
    query = db.query(Document).filter(Document.user_id == user_id)

    total = query.with_entities(func.count(Document.id)).scalar()

    documents = query.order_by(Document.updated_at.desc()).limit(limit).offset(offset).all()

    return documents, total or 0


def update_document(
    db: Session,
    document: Document,
    document_update: DocumentUpdate,
) -> Document:
    """Update a document."""
    update_data = document_update.model_dump(exclude_unset=True)
    autosave = update_data.pop("autosave", False)

    # Update provided fields
    for field, value in update_data.items():
        setattr(document, field, value)

    # Always update updated_at
    document.updated_at = utcnow()

    # Update last_saved_at if autosave is true
    if autosave:
        document.last_saved_at = utcnow()

    db.commit()
    db.refresh(document)
    logger.info(f"Updated document {document.id} (autosave={autosave})")
    return document


def delete_document(db: Session, document: Document) -> None:
    """Delete a document."""
    document_id = document.id
    db.delete(document)
    db.commit()
    logger.info(f"Deleted document {document_id}")
