"""Aggregate root base."""

from __future__ import annotations

from forge_domain.shared.domain_event import DomainEvent
from forge_domain.shared.entity import Entity
from forge_domain.shared.identifiers import Identifier


class AggregateRoot[TId: Identifier](Entity[TId]):
    """An entity that is the entry-point to a consistency boundary.

    An aggregate root guards the invariants of everything inside its boundary;
    outside code may reference only the root, never its internals. As its state
    changes the root *records* :class:`DomainEvent`\\ s. After the aggregate is
    persisted, the application layer *pulls* those events and dispatches them.

    Pending events are held in memory only and are never part of the aggregate's
    persisted state — persistence adapters must ignore them.
    """

    def __init__(self, id: TId) -> None:
        super().__init__(id)
        self._pending_events: list[DomainEvent] = []

    def record_event(self, event: DomainEvent) -> None:
        """Buffer a domain event to be dispatched after persistence."""
        self._pending_events.append(event)

    def pull_events(self) -> list[DomainEvent]:
        """Return the buffered events and clear the buffer.

        Called by the application layer once the aggregate has been saved.
        """
        events = list(self._pending_events)
        self._pending_events.clear()
        return events

    @property
    def has_pending_events(self) -> bool:
        return bool(self._pending_events)
