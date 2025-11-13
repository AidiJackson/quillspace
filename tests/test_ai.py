"""Tests for AI endpoints."""

from fastapi.testclient import TestClient


def test_rewrite(client: TestClient, user_a_headers: dict):
    """Test text rewriting with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/rewrite",
        json={"text": "Hello world", "instructions": "make it formal"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["original_text"] == "Hello world"
    assert "[REWRITTEN]" in data["rewritten_text"]
    assert "[make it formal]" in data["rewritten_text"]
    assert "metadata" in data


def test_expand(client: TestClient, user_a_headers: dict):
    """Test text expansion with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/expand",
        json={"text": "Short text"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["original_text"] == "Short text"
    assert "expanded" in data["expanded_text"].lower()
    assert len(data["expanded_text"]) > len(data["original_text"])


def test_shorten(client: TestClient, user_a_headers: dict):
    """Test text shortening with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/shorten",
        json={"text": "This is a long text that needs to be shortened significantly"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["original_text"] == "This is a long text that needs to be shortened significantly"
    assert "..." in data["shortened_text"]
    assert len(data["shortened_text"]) < len(data["original_text"])


def test_outline(client: TestClient, user_a_headers: dict):
    """Test outline generation with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/outline",
        json={"goal": "Write a blog post"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert len(data["items"]) > 0
    # Check structure of outline items
    first_item = data["items"][0]
    assert "level" in first_item
    assert "text" in first_item
    assert "children" in first_item


def test_plan(client: TestClient, user_a_headers: dict):
    """Test plan generation with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/plan",
        json={"goal": "Launch a product", "context": "Tech startup"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["goal"] == "Launch a product"
    assert "steps" in data
    assert len(data["steps"]) > 0
    # Check structure of plan steps
    first_step = data["steps"][0]
    assert "step" in first_step
    assert "description" in first_step


def test_score(client: TestClient, user_a_headers: dict):
    """Test text scoring with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/score",
        json={"text": "This is a well-written piece of content"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "clarity" in data
    assert "tone" in data
    assert "persuasion" in data
    assert "overall" in data
    # Verify scores are in valid range
    assert 0 <= data["clarity"] <= 100
    assert 0 <= data["tone"] <= 100
    assert 0 <= data["persuasion"] <= 100
    assert 0 <= data["overall"] <= 100


def test_edit_pass_grammar(client: TestClient, user_a_headers: dict):
    """Test grammar edit pass with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/edit-pass",
        json={"text": "This text needs editing", "mode": "grammar"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["original_text"] == "This text needs editing"
    assert "[GRAMMAR-CHECKED]" in data["edited_text"]
    assert data["mode"] == "grammar"


def test_edit_pass_persuasion(client: TestClient, user_a_headers: dict):
    """Test persuasion edit pass with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/edit-pass",
        json={"text": "Buy this product", "mode": "persuasion"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "[PERSUASIVE]" in data["edited_text"]
    assert data["mode"] == "persuasion"


def test_edit_pass_defence(client: TestClient, user_a_headers: dict):
    """Test defence edit pass with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/edit-pass",
        json={"text": "Our position is strong", "mode": "defence"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "[DEFENSIVE]" in data["edited_text"]
    assert data["mode"] == "defence"


def test_edit_pass_pitch(client: TestClient, user_a_headers: dict):
    """Test pitch edit pass with FakeAIClient."""
    response = client.post(
        "/api/v1/ai/edit-pass",
        json={"text": "Invest in our company", "mode": "pitch"},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert "[PITCH-OPTIMIZED]" in data["edited_text"]
    assert data["mode"] == "pitch"
