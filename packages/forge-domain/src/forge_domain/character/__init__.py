"""Character context — the digital embodiment of the user."""

from __future__ import annotations

from forge_domain.character.character import Character, CharacterId
from forge_domain.character.events import (
    CharacterCreated,
    CharacterLevelledUp,
    IdentityRedefined,
)
from forge_domain.character.repository import CharacterRepository

__all__ = [
    "Character",
    "CharacterCreated",
    "CharacterId",
    "CharacterLevelledUp",
    "CharacterRepository",
    "IdentityRedefined",
]
