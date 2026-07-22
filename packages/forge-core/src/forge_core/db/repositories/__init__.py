"""Repository adapters — concrete implementations of domain repository ports."""

from __future__ import annotations

from forge_core.db.repositories.character_repository import (
    SqlAlchemyCharacterRepository,
)

__all__ = ["SqlAlchemyCharacterRepository"]
