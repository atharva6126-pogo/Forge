"""Domain event base."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass(frozen=True, kw_only=True)
class DomainEvent:
    """Something meaningful that happened in the domain, phrased in the past tense.

    Domain events are immutable facts. They carry the minimal data other parts of
    the system (or other bounded contexts) need in order to react — without the
    emitter knowing who, if anyone, is listening. Subclasses add payload fields.

    See docs/EVENTS.md for the catalogue and naming rules.
    """

    event_id: uuid.UUID = field(default_factory=uuid.uuid4)
    occurred_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    @property
    def name(self) -> str:
        """The event's canonical name (its class name, e.g. ``QuestCompleted``)."""
        return type(self).__name__
