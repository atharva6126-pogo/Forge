"""Entity base."""

from __future__ import annotations

from abc import ABC

from forge_domain.shared.identifiers import Identifier


class Entity[TId: Identifier](ABC):  # noqa: B024 (marker ABC by design)
    """Base class for entities — objects defined by identity, not attributes.

    Declared abstract deliberately even though it has no abstract members: there
    is no such thing as "an Entity" in the domain, only a Character, a Quest, or
    a Skill. ABC prevents direct instantiation.

    Two entities are equal if and only if they are the same type and share the
    same identifier, even when every other attribute differs. This is deliberately
    the opposite of a :class:`~forge_domain.shared.value_object.ValueObject`, whose
    equality is by value.
    """

    def __init__(self, id: TId) -> None:
        self._id = id

    @property
    def id(self) -> TId:
        return self._id

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Entity):
            return NotImplemented
        return type(self) is type(other) and self._id == other._id

    def __hash__(self) -> int:
        return hash((type(self), self._id))

    def __repr__(self) -> str:
        return f"{type(self).__name__}(id={self._id})"
