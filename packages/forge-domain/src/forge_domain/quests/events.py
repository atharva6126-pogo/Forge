"""Quest domain events. See docs/EVENTS.md."""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.quests.quest import QuestId
from forge_domain.shared.domain_event import DomainEvent


@dataclass(frozen=True, kw_only=True)
class QuestCreated(DomainEvent):
    """A quest was drafted (by the user or proposed by the AI)."""

    quest_id: QuestId


@dataclass(frozen=True, kw_only=True)
class QuestActivated(DomainEvent):
    """The user committed to a quest."""

    quest_id: QuestId


@dataclass(frozen=True, kw_only=True)
class QuestCompleted(DomainEvent):
    """A quest was completed — triggers XP award and virtue/skill growth."""

    quest_id: QuestId


@dataclass(frozen=True, kw_only=True)
class QuestAbandoned(DomainEvent):
    """The user abandoned an active quest."""

    quest_id: QuestId
