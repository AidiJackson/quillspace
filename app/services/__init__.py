"""Service layer for business logic."""

from app.services.ai_engine import AIClient, FakeAIClient, OpenAIAIClient, get_ai_client
from app.services.documents import (
    create_document,
    delete_document,
    get_document,
    get_documents,
    update_document,
)
from app.services.exports import export_to_docx, export_to_pdf
from app.services.versions import create_version, get_version, get_versions, restore_version

__all__ = [
    # AI
    "AIClient",
    "FakeAIClient",
    "OpenAIAIClient",
    "get_ai_client",
    # Documents
    "create_document",
    "get_document",
    "get_documents",
    "update_document",
    "delete_document",
    # Versions
    "create_version",
    "get_versions",
    "get_version",
    "restore_version",
    # Exports
    "export_to_pdf",
    "export_to_docx",
]
