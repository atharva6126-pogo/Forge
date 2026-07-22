"""Value object base."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ValueObject:
    """Base class for value objects.

    Value objects are immutable and compared by the equality of their attributes
    (provided automatically by the frozen dataclass). They have no identity of
    their own: two value objects with equal fields are interchangeable — the
    opposite of an :class:`~forge_domain.shared.entity.Entity`.

    Subclasses should be declared as frozen dataclasses and validate their
    invariants in ``__post_init__``.
    """
