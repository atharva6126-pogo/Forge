"""Async SQLAlchemy engine and session wiring.

The engine/sessionmaker are created lazily and cached per process. ``get_session``
is the FastAPI dependency that hands a scoped :class:`AsyncSession` to request
handlers and repository adapters (which live in ``forge_core``).
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from functools import lru_cache

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from forge_core.config import get_settings


@lru_cache
def get_engine() -> AsyncEngine:
    """Create (once) and return the process-wide async engine."""
    settings = get_settings()
    return create_async_engine(settings.database_url, echo=settings.debug)


@lru_cache
def get_sessionmaker() -> async_sessionmaker[AsyncSession]:
    """Return the process-wide session factory."""
    return async_sessionmaker(get_engine(), expire_on_commit=False)


async def get_session() -> AsyncIterator[AsyncSession]:
    """FastAPI dependency: yield a scoped async session, closed on exit."""
    async with get_sessionmaker()() as session:
        yield session
