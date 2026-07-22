"""SQLAlchemy adapter for the Character repository port.

STATUS: documented skeleton. The class lives in the OUTER layer: it depends
inward on the domain port and knows about the ORM, while the domain knows nothing
about it (Dependency Inversion). Row <-> aggregate mapping is deferred with the
rest of the persistence rules — no migrations exist yet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.ext.asyncio import AsyncSession

from forge_domain.character import Character, CharacterId

if TYPE_CHECKING:
    # Compile-time proof that this adapter satisfies the domain port, without a
    # runtime import of the Protocol.
    from forge_domain.character.repository import CharacterRepository


class SqlAlchemyCharacterRepository:
    """Persist :class:`Character` aggregates via SQLAlchemy.

    Structurally implements ``forge_domain.character.repository.CharacterRepository``.
    """

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get(self, id: CharacterId) -> Character | None:
        # TODO(persistence): SELECT CharacterModel, map row -> Character aggregate.
        raise NotImplementedError

    async def add(self, aggregate: Character) -> None:
        # TODO(persistence): map aggregate -> CharacterModel, session.add(...).
        raise NotImplementedError

    async def remove(self, aggregate: Character) -> None:
        # TODO(persistence): delete the corresponding CharacterModel row.
        raise NotImplementedError


if TYPE_CHECKING:
    _port_check: type[CharacterRepository] = SqlAlchemyCharacterRepository
