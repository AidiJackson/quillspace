"""Tests for document endpoints."""

from fastapi.testclient import TestClient


def test_create_document(client: TestClient, user_a_headers: dict):
    """Test creating a document."""
    response = client.post(
        "/api/v1/documents",
        json={"title": "Test Document", "content": "This is a test."},
        headers=user_a_headers,
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Document"
    assert data["content"] == "This is a test."
    assert data["user_id"] == "user_a"
    assert "id" in data
    assert "created_at" in data


def test_create_document_with_default_content(client: TestClient, user_a_headers: dict):
    """Test creating a document with default empty content."""
    response = client.post(
        "/api/v1/documents",
        json={"title": "Empty Document"},
        headers=user_a_headers,
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Empty Document"
    assert data["content"] == ""


def test_list_documents(client: TestClient, user_a_headers: dict):
    """Test listing documents for a user."""
    # Create two documents
    client.post(
        "/api/v1/documents",
        json={"title": "Doc 1"},
        headers=user_a_headers,
    )
    client.post(
        "/api/v1/documents",
        json={"title": "Doc 2"},
        headers=user_a_headers,
    )

    # List documents
    response = client.get("/api/v1/documents", headers=user_a_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2
    assert len(data["items"]) == 2
    assert data["limit"] == 20
    assert data["offset"] == 0


def test_list_documents_pagination(client: TestClient, user_a_headers: dict):
    """Test document pagination."""
    # Create 3 documents
    for i in range(3):
        client.post(
            "/api/v1/documents",
            json={"title": f"Doc {i}"},
            headers=user_a_headers,
        )

    # Get first page
    response = client.get("/api/v1/documents?limit=2&offset=0", headers=user_a_headers)
    data = response.json()
    assert data["total"] == 3
    assert len(data["items"]) == 2
    assert data["limit"] == 2
    assert data["offset"] == 0

    # Get second page
    response = client.get("/api/v1/documents?limit=2&offset=2", headers=user_a_headers)
    data = response.json()
    assert data["total"] == 3
    assert len(data["items"]) == 1
    assert data["offset"] == 2


def test_get_document(client: TestClient, user_a_headers: dict):
    """Test getting a specific document."""
    # Create document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "Test Doc", "content": "Content here"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # Get document
    response = client.get(f"/api/v1/documents/{doc_id}", headers=user_a_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == doc_id
    assert data["title"] == "Test Doc"
    assert data["content"] == "Content here"


def test_get_document_not_found(client: TestClient, user_a_headers: dict):
    """Test getting a non-existent document."""
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = client.get(f"/api/v1/documents/{fake_id}", headers=user_a_headers)

    assert response.status_code == 404


def test_user_cannot_access_other_users_document(
    client: TestClient,
    user_a_headers: dict,
    user_b_headers: dict,
):
    """Test that user B cannot access user A's document."""
    # User A creates a document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "User A Doc"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # User B tries to access it
    response = client.get(f"/api/v1/documents/{doc_id}", headers=user_b_headers)

    assert response.status_code == 404


def test_update_document(client: TestClient, user_a_headers: dict):
    """Test updating a document."""
    # Create document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "Original Title", "content": "Original content"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # Update document
    response = client.put(
        f"/api/v1/documents/{doc_id}",
        json={"title": "Updated Title", "content": "Updated content"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["content"] == "Updated content"


def test_update_document_with_autosave(client: TestClient, user_a_headers: dict):
    """Test that autosave flag updates last_saved_at."""
    # Create document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "Test Doc"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]
    original_last_saved = create_response.json()["last_saved_at"]

    # Update without autosave
    response = client.put(
        f"/api/v1/documents/{doc_id}",
        json={"content": "New content", "autosave": False},
        headers=user_a_headers,
    )
    assert response.json()["last_saved_at"] == original_last_saved

    # Update with autosave
    response = client.put(
        f"/api/v1/documents/{doc_id}",
        json={"content": "Newer content", "autosave": True},
        headers=user_a_headers,
    )
    # last_saved_at should be updated
    assert response.json()["last_saved_at"] != original_last_saved


def test_delete_document(client: TestClient, user_a_headers: dict):
    """Test deleting a document."""
    # Create document
    create_response = client.post(
        "/api/v1/documents",
        json={"title": "To Delete"},
        headers=user_a_headers,
    )
    doc_id = create_response.json()["id"]

    # Delete document
    response = client.delete(f"/api/v1/documents/{doc_id}", headers=user_a_headers)
    assert response.status_code == 204

    # Verify it's deleted
    response = client.get(f"/api/v1/documents/{doc_id}", headers=user_a_headers)
    assert response.status_code == 404
