"""Application configuration using Pydantic Settings."""

from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Environment
    ENV: str = Field(default="local", description="Environment name")
    DEBUG: bool = Field(default=True, description="Debug mode")

    # Project metadata
    PROJECT_NAME: str = Field(default="QuillSpace", description="Project name")
    VERSION: str = Field(default="0.1.0", description="API version")
    API_V1_STR: str = Field(default="/api/v1", description="API v1 prefix")

    # Database
    DATABASE_URL: str = Field(
        default="sqlite:///./quillspace.db",
        description="Database connection URL",
    )

    # OpenAI
    OPENAI_API_KEY: Optional[str] = Field(
        default=None,
        description="OpenAI API key for AI features",
    )

    # Auth defaults
    DEFAULT_USER_TIER: str = Field(
        default="TRIAL",
        description="Default tier for users without explicit tier",
    )


# Global settings instance
settings = Settings()
