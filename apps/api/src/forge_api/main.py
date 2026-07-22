"""Application factory — the composition root of the backend.

Everything is wired here: settings are loaded and validated, logging is
configured, and routers are mounted. Using a factory (rather than a module-level
app object built at import time) keeps tests isolated and makes future dependency
injection explicit. This module contains no business logic — it only assembles.
"""

from __future__ import annotations

from fastapi import FastAPI

from forge_api.api.router import api_router
from forge_core.config import get_settings
from forge_core.logging import configure_logging


def create_app() -> FastAPI:
    """Build and return a configured :class:`FastAPI` application."""
    settings = get_settings()
    configure_logging(json_logs=settings.environment == "production")

    app = FastAPI(
        title="Forge API",
        version="0.0.0",
        debug=settings.debug,
    )
    app.include_router(api_router)
    return app


# ASGI entry-point for `uvicorn forge_api.main:app`.
app = create_app()
