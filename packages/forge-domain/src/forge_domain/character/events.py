"""Character domain events. See docs/EVENTS.md."""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.character.character import CharacterId
from forge_domain.shared.domain_event import DomainEvent


@dataclass(frozen=True, kw_only=True)
class CharacterCreated(DomainEvent):
    """A new Character was created (start of a user's journey)."""

    character_id: CharacterId


@dataclass(frozen=True, kw_only=True)
class IdentityRedefined(DomainEvent):
    """The user rewrote who they are trying to become."""

    character_id: CharacterId


@dataclass(frozen=True, kw_only=True)
class CharacterLevelledUp(DomainEvent):
    """The Character crossed an XP threshold into a new level."""

    character_id: CharacterId
    new_level: int
