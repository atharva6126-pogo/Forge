"""forge-core — Forge's infrastructure and shared kernel.

Sits directly outside the pure domain. Provides validated configuration,
logging, the SQLAlchemy persistence layer, and repository adapters that translate
between ORM rows and domain aggregates. Depends inward on ``forge_domain`` and
never the other way around.
"""

from __future__ import annotations

__all__ = ["__version__"]

__version__ = "0.0.0"
