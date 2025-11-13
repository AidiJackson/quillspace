"""Pytest configuration and fixtures."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.db.base import Base
from app.db.session import get_db
from app.main import app

# Import models to ensure they're registered with Base.metadata
from app.models import Document, DocumentVersion, UserSnapshot  # noqa: F401

# Use file-based SQLite for testing
import os
import tempfile

TEST_DB_PATH = os.path.join(tempfile.gettempdir(), "quillspace_test.db")
TEST_DATABASE_URL = f"sqlite:///{TEST_DB_PATH}"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Create tables once at module level
Base.metadata.create_all(bind=engine)


@pytest.fixture(scope="function")
def db() -> Session:
    """
    Create a fresh database session for each test.

    Yields a database session and cleans up afterwards.
    """
    # Create session
    session = TestingSessionLocal()

    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        # Clean up data after each test
        for table in reversed(Base.metadata.sorted_tables):
            session.execute(table.delete())
        session.commit()
        session.close()


@pytest.fixture(scope="function")
def client(db: Session) -> TestClient:
    """
    Create a test client with database dependency override.

    Uses the test database session instead of the real one.
    """

    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Clean up override
    app.dependency_overrides.clear()


@pytest.fixture
def user_a_headers() -> dict:
    """Headers for user A."""
    return {
        "X-User-Id": "user_a",
        "X-User-Tier": "PRO",
    }


@pytest.fixture
def user_b_headers() -> dict:
    """Headers for user B."""
    return {
        "X-User-Id": "user_b",
        "X-User-Tier": "TRIAL",
    }
