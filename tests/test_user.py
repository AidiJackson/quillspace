"""Tests for user and style profile endpoints."""

from fastapi.testclient import TestClient


def test_get_current_user_info(client: TestClient, user_a_headers: dict):
    """Test getting current user info."""
    response = client.get("/api/v1/me", headers=user_a_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "user_a"
    assert data["tier"] == "PRO"
    assert data["style_profile"] == {}


def test_update_style_profile(client: TestClient, user_a_headers: dict):
    """Test updating user style profile."""
    style_profile = {
        "tone": "professional",
        "verbosity": "concise",
        "preferences": ["active_voice", "simple_words"],
    }

    response = client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": style_profile},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "user_a"
    assert data["style_profile"] == style_profile


def test_get_user_info_after_profile_update(client: TestClient, user_a_headers: dict):
    """Test that user info includes updated style profile."""
    # Create style profile
    style_profile = {"tone": "casual", "formality": "low"}
    client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": style_profile},
        headers=user_a_headers,
    )

    # Get user info
    response = client.get("/api/v1/me", headers=user_a_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["style_profile"] == style_profile


def test_update_existing_style_profile(client: TestClient, user_a_headers: dict):
    """Test updating an existing style profile."""
    # Create initial profile
    initial_profile = {"tone": "formal"}
    client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": initial_profile},
        headers=user_a_headers,
    )

    # Update profile
    updated_profile = {"tone": "casual", "verbosity": "verbose"}
    response = client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": updated_profile},
        headers=user_a_headers,
    )

    assert response.status_code == 200
    data = response.json()
    assert data["style_profile"] == updated_profile

    # Verify the update persisted
    response = client.get("/api/v1/me", headers=user_a_headers)
    assert response.json()["style_profile"] == updated_profile


def test_different_users_have_separate_profiles(
    client: TestClient,
    user_a_headers: dict,
    user_b_headers: dict,
):
    """Test that different users have separate style profiles."""
    # User A creates a profile
    user_a_profile = {"tone": "professional"}
    client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": user_a_profile},
        headers=user_a_headers,
    )

    # User B creates a different profile
    user_b_profile = {"tone": "casual"}
    client.put(
        "/api/v1/me/style-profile",
        json={"style_profile": user_b_profile},
        headers=user_b_headers,
    )

    # Verify User A still has their profile
    response = client.get("/api/v1/me", headers=user_a_headers)
    assert response.json()["style_profile"] == user_a_profile

    # Verify User B has their profile
    response = client.get("/api/v1/me", headers=user_b_headers)
    assert response.json()["style_profile"] == user_b_profile
