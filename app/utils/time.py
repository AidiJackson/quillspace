"""Time utilities for the application."""

from datetime import datetime, timezone


def utcnow() -> datetime:
    """Get the current UTC time with timezone info."""
    return datetime.now(timezone.utc)
