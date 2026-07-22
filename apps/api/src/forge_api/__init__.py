"""forge-api — the Forge HTTP backend (FastAPI).

The composition root: it assembles settings, logging, persistence, and routers.
No business logic lives here — rules live in ``forge_domain``, infrastructure in
``forge_core``. See docs/SYSTEM_ARCHITECTURE.md.
"""

from __future__ import annotations

__all__ = ["__version__"]

__version__ = "0.0.0"
