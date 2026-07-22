"""SQLAlchemy declarative base."""

from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Declarative base carrying the metadata for ALL Forge ORM models.

    Alembic (in ``apps/api``) autogenerates migrations against ``Base.metadata``,
    so every persistence model must ultimately import from here. These ORM classes
    are *persistence* models and are intentionally kept separate from the domain
    aggregates in ``forge_domain`` (docs/adr/0008). Repository adapters translate
    between a row and an aggregate; the domain never imports anything from this
    module.
    """
