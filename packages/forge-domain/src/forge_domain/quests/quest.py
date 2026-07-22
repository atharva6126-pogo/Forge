"""Quest aggregate root.

STATUS: documented skeleton — status accessor is real; transition guards are
deferred (see docs/QUEST_SYSTEM.md).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.identifiers import Identifier


class QuestStatus(Enum):
    """The lifecycle states of a Quest.

    Transitions: ``DRAFT -> ACTIVE -> {COMPLETED | ABANDONED | EXPIRED}``.
    """

    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    ABANDONED = "abandoned"
    EXPIRED = "expired"


@dataclass(frozen=True, slots=True)
class QuestId(Identifier):
    """Strongly-typed identifier for a :class:`Quest`."""


class Quest(AggregateRoot[QuestId]):
    """A bounded, time-aware commitment that yields XP and virtue growth.

    Quests are Forge's primary action loop: the AI proposes them, the user accepts
    them, and completing one awards XP (docs/XP_SYSTEM.md) weighted by the virtues
    it exercises (docs/VIRTUE_SYSTEM.md) while advancing related Skills
    (docs/SKILL_SYSTEM.md). The aggregate guards its own state transitions.

    Rules deferred: transition guards, expiry, reward computation.
    """

    def __init__(
        self,
        id: QuestId,
        title: str,
        status: QuestStatus = QuestStatus.DRAFT,
    ) -> None:
        super().__init__(id)
        self._title = title
        self._status = status

    @property
    def title(self) -> str:
        return self._title

    @property
    def status(self) -> QuestStatus:
        return self._status

    def activate(self) -> None:
        """``DRAFT -> ACTIVE``. TODO(domain): guard transition, record event."""
        raise NotImplementedError

    def complete(self) -> None:
        """``ACTIVE -> COMPLETED``. TODO(domain): guard, compute rewards, record."""
        raise NotImplementedError

    def abandon(self) -> None:
        """``ACTIVE -> ABANDONED``. TODO(domain): guard transition, record event."""
        raise NotImplementedError
