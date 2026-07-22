"""Character persistence model.

STATUS: minimal stub. A *persistence* representation, deliberately distinct from
the ``forge_domain`` Character aggregate. Columns mirror storage concerns
(nullability, indexing, length), not domain behaviour. Full columns land with
feature work and the first Alembic migration (none exist yet).
"""

from __future__ import annotations

import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from forge_core.db.base import Base


class CharacterModel(Base):
    """SQLAlchemy row for a Character. Mapping row <-> aggregate is the adapter's job."""

    __tablename__ = "characters"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True)
    identity_statement: Mapped[str] = mapped_column(String(500))
