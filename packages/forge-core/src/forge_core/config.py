"""Validated application settings.

Reading configuration through a single validated ``Settings`` object — rather than
scattered ``os.environ`` lookups — means a missing or malformed variable fails
fast at startup with a clear error, never deep inside a request handler. This is
the backend half of "validate config at both edges"
(docs/adr/0009-config-validation-both-edges.md).
"""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Process-wide configuration, loaded and validated from the environment."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    environment: str = Field(
        default="development",
        description="Deployment environment: development | test | production.",
    )
    debug: bool = Field(default=False)

    # --- Data stores -------------------------------------------------------
    database_url: str = Field(
        default="postgresql+psycopg://forge:forge@localhost:5432/forge",
        description="SQLAlchemy DSN for the primary Postgres (pgvector) database.",
    )
    redis_url: str = Field(default="redis://localhost:6379/0")

    # --- AI providers (consumed by forge_ai; declared here to keep config central).
    openai_api_key: str | None = Field(default=None)
    anthropic_api_key: str | None = Field(default=None)


@lru_cache
def get_settings() -> Settings:
    """Return a process-cached :class:`Settings` instance (evaluated once)."""
    return Settings()
