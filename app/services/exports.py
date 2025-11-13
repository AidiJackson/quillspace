"""Export service for generating document exports."""

import base64

from app.core.logging import get_logger
from app.models.document import Document

logger = get_logger(__name__)


def export_to_pdf(document: Document) -> str:
    """
    Export document to PDF format.

    Returns base64-encoded PDF content.
    For MVP, this is a placeholder implementation.
    """
    # Placeholder: Create fake PDF content
    pdf_content = f"PDF: {document.title}\n\n{document.content}"
    pdf_bytes = pdf_content.encode("utf-8")
    base64_content = base64.b64encode(pdf_bytes).decode("utf-8")

    logger.info(f"Exported document {document.id} to PDF")
    return base64_content


def export_to_docx(document: Document) -> str:
    """
    Export document to DOCX format.

    Returns base64-encoded DOCX content.
    For MVP, this is a placeholder implementation.
    """
    # Placeholder: Create fake DOCX content
    docx_content = f"DOCX: {document.title}\n\n{document.content}"
    docx_bytes = docx_content.encode("utf-8")
    base64_content = base64.b64encode(docx_bytes).decode("utf-8")

    logger.info(f"Exported document {document.id} to DOCX")
    return base64_content
