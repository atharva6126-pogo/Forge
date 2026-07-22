"""Character repository port."""

from __future__ import annotations

from typing import Protocol

from forge_domain.character.character import Character, CharacterId
from forge_domain.shared.repository import Repository


class CharacterRepository(Repository[CharacterId, Character], Protocol):
    """Persistence port for the :class:`Character` aggregate.

    Inherits ``get`` / ``add`` / ``remove`` from the generic
    :class:`~forge_domain.shared.repository.Repository`. Character-specific queries
    (kept minimal) would be added here. The concrete adapter lives in
    ``forge_core``.
    """
