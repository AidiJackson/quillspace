"""Database initialization utilities."""

from app.core.logging import get_logger
from app.db.base import Base
from app.db.session import engine

# Import all models to ensure they're registered with Base.metadata
from app.models import Document, DocumentVersion, UserSnapshot  # noqa: F401

logger = get_logger(__name__)


def init_db() -> None:
    """
    Initialize the database by creating all tables.

    Note: In production, use Alembic migrations instead.
    This is mainly for testing and local development.
    """
    logger.info("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables created successfully.")


def drop_db() -> None:
    """
    Drop all database tables.

    Warning: This will delete all data!
    Use with caution, primarily for testing.
    """
    logger.warning("Dropping all database tables...")
    Base.metadata.drop_all(bind=engine)
    logger.info("Database tables dropped successfully.")
