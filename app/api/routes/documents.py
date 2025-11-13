"""Document management endpoints."""

from typing import Annotated


from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.schemas.document import (
    DocumentCreate,
    DocumentDetail,
    DocumentListResponse,
    DocumentUpdate,
)
from app.schemas.user import CurrentUser
from app.services import documents as document_service

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", response_model=DocumentDetail, status_code=status.HTTP_201_CREATED)
def create_document(
    document_in: DocumentCreate,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> DocumentDetail:
    """
    Create a new document.

    The document will be associated with the current user.
    """
    document = document_service.create_document(db, current_user.user_id, document_in)
    return DocumentDetail.model_validate(document)


@router.get("", response_model=DocumentListResponse)
def list_documents(
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> DocumentListResponse:
    """
    List documents for the current user.

    Supports pagination via limit and offset parameters.
    """
    documents, total = document_service.get_documents(
        db,
        current_user.user_id,
        limit=limit,
        offset=offset,
    )
    return DocumentListResponse(
        items=[doc for doc in documents],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/{document_id}", response_model=DocumentDetail)
def get_document(
    document_id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> DocumentDetail:
    """
    Get a specific document by ID.

    Only the document owner can access it.
    """
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )
    return DocumentDetail.model_validate(document)


@router.put("/{document_id}", response_model=DocumentDetail)
def update_document(
    document_id: str,
    document_update: DocumentUpdate,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> DocumentDetail:
    """
    Update a document.

    Only the document owner can update it.
    Set autosave=true to update last_saved_at timestamp.
    """
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    updated_document = document_service.update_document(db, document, document_update)
    return DocumentDetail.model_validate(updated_document)


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(
    document_id: str,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> None:
    """
    Delete a document.

    Only the document owner can delete it.
    """
    document = document_service.get_document(db, document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    document_service.delete_document(db, document)
