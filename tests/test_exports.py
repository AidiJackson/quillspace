"""Tests for export endpoints."""

import base64

from fastapi.testclient import TestClient


def test_export_pdf(client: TestClient, user_a_headers: dict):
    """Test PDF export."""
    # Create a document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "Export Test", "content": "This will be exported"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # Export to PDF
    response = client.post(
        "/api/v1/exports/pdf",
        json={"document_id": doc_id},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "content_base64" in data

    # Verify it's valid base64
    decoded = base64.b64decode(data["content_base64"]).decode("utf-8")
    assert "PDF:" in decoded
    assert "Export Test" in decoded
    assert "This will be exported" in decoded


def test_export_docx(client: TestClient, user_a_headers: dict):
    """Test DOCX export."""
    # Create a document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "DOCX Export", "content": "Content for DOCX"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # Export to DOCX
    response = client.post(
        "/api/v1/exports/docx",
        json={"document_id": doc_id},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "content_base64" in data

    # Verify it's valid base64
    decoded = base64.b64decode(data["content_base64"]).decode("utf-8")
    assert "DOCX:" in decoded
    assert "DOCX Export" in decoded
    assert "Content for DOCX" in decoded


def test_export_nonexistent_document(client: TestClient, user_a_headers: dict):
    """Test exporting a non-existent document."""
    fake_id = "00000000-0000-0000-0000-000000000000"

    response = client.post(
        "/api/v1/exports/pdf",
        json={"document_id": fake_id},
        headers=user_a_headers,
    )

    assert response.status_code == 404


def test_export_other_users_document(
    client: TestClient,
    user_a_headers: dict,
    user_b_headers: dict,
):
    """Test that user cannot export another user's document."""
    # User A creates a document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "Private Doc"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # User B tries to export it
    response = client.post(
        "/api/v1/exports/pdf",
        json={"document_id": doc_id},
        headers=user_b_headers,
    )

    assert response.status_code == 404
