"""Document export endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.schemas.user import CurrentUser
from app.services import documents as document_service
from app.services.exports import export_to_docx, export_to_pdf

router = APIRouter(prefix="/exports", tags=["exports"])


class ExportRequest(BaseModel):
    """Request schema for exports."""

    document_id: str


class ExportResponse(BaseModel):
    """Response schema for exports."""

    content_base64: str


@router.post("/pdf", response_model=ExportResponse)
def export_pdf(
    request: ExportRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> ExportResponse:
    """
    Export a document to PDF format.

    Returns base64-encoded PDF content.
    """
    document = document_service.get_document(db, request.document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    pdf_content = export_to_pdf(document)
    return ExportResponse(content_base64=pdf_content)


@router.post("/docx", response_model=ExportResponse)
def export_docx(
    request: ExportRequest,
    current_user: Annotated[CurrentUser, Depends(get_current_user)],
    db: Annotated[Session, Depends(get_db)],
) -> ExportResponse:
    """
    Export a document to DOCX format.

    Returns base64-encoded DOCX content.
    """
    document = document_service.get_document(db, request.document_id, current_user.user_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found",
        )

    docx_content = export_to_docx(document)
    return ExportResponse(content_base64=docx_content)
