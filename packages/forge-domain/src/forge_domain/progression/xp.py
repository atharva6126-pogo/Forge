"""XP value object.

STATUS: documented skeleton. See docs/XP_SYSTEM.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.shared.value_object import ValueObject


@dataclass(frozen=True)
class XP(ValueObject):
    """An immutable, non-negative quantity of experience.

    Arithmetic returns new ``XP`` instances (value-object semantics); XP is never
    mutated in place. Whether combining XP is ever capped is an
    :mod:`~forge_domain.progression.progression` concern, not this type's.

    Invariants (deferred): ``amount >= 0``.
    """

    amount: int

    def __post_init__(self) -> None:
        # TODO(domain): enforce amount >= 0.
        ...

    def __add__(self, other: XP) -> XP:
        # TODO(domain): return XP(self.amount + other.amount) once bounds/caps
        # from XP_SYSTEM.md are defined.
        raise NotImplementedError
