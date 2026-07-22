"""Top-level API router that aggregates every route module."""

from __future__ import annotations

from fastapi import APIRouter

from forge_api.api.routes import health

api_router = APIRouter()
api_router.include_router(health.router, tags=["system"])
