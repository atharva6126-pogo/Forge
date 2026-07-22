"""Level value object.

STATUS: documented skeleton. See docs/XP_SYSTEM.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.shared.value_object import ValueObject


@dataclass(frozen=True)
class Level(ValueObject):
    """A character level derived from accumulated XP.

    The XP-to-Level curve is owned by the
    :class:`~forge_domain.progression.progression.Progression` domain service, not
    by this value object — ``Level`` merely names the result.

    Invariants (deferred): ``value >= 1``.
    """

    value: int

    def __post_init__(self) -> None:
        # TODO(domain): enforce value >= 1.
        ...
