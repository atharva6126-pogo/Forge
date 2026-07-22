"""Health/liveness route.

The only endpoint that exists at scaffold time. Intentionally trivial: it reports
that the process is up, and does NOT check downstream dependencies yet (a readiness
probe with DB/Redis checks is future work).
"""

from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class HealthResponse(BaseModel):
    """Response body for the health probe."""

    status: str


@router.get("/health", summary="Liveness probe")
async def health() -> HealthResponse:
    """Return ``{"status": "ok"}`` when the service is running."""
    return HealthResponse(status="ok")
