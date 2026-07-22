"""ORM persistence models.

Importing this package registers every model on ``Base.metadata`` so Alembic can
see them. Add new models here as they are created.
"""

from __future__ import annotations

from forge_core.db.models.character import CharacterModel

__all__ = ["CharacterModel"]
