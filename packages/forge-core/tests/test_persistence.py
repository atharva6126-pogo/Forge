"""Persistence layer smoke tests."""

from __future__ import annotations

import forge_core.db.models  # noqa: F401 — registers models on Base.metadata
from forge_core.db.base import Base
from forge_core.db.repositories import SqlAlchemyCharacterRepository


def test_character_table_is_registered() -> None:
    assert "characters" in Base.metadata.tables


def test_character_repository_adapter_is_importable() -> None:
    # Structural conformance to the domain port is checked by mypy; here we just
    # confirm the adapter type is wired up and importable.
    assert SqlAlchemyCharacterRepository.__name__ == "SqlAlchemyCharacterRepository"
