"""Generic repository port."""

from __future__ import annotations

from typing import Protocol

from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.identifiers import Identifier


class Repository[TId: Identifier, TAggregate: AggregateRoot[Identifier]](Protocol):
    """Persistence *port* for an aggregate.

    Declared as a ``Protocol`` so the domain states WHAT persistence it needs
    without knowing HOW. Concrete adapters (SQLAlchemy, in-memory, …) live in an
    outer layer (``forge_core``) and depend inward on this port — the domain never
    depends on them. This Dependency Inversion is what keeps business rules free of
    the database. See docs/adr/0008-domain-vs-persistence-separation.md.

    A repository deals only in whole aggregates, one at a time — it is not a
    general query service.
    """

    async def get(self, id: TId) -> TAggregate | None:
        """Load an aggregate by identity, or ``None`` if it does not exist."""
        ...

    async def add(self, aggregate: TAggregate) -> None:
        """Persist a new aggregate."""
        ...

    async def remove(self, aggregate: TAggregate) -> None:
        """Delete an existing aggregate."""
        ...
