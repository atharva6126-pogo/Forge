"""Virtue value object and taxonomy.

STATUS: documented skeleton. See docs/VIRTUE_SYSTEM.md for the full model.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from forge_domain.shared.value_object import ValueObject


class VirtueKind(Enum):
    """The virtues Forge cultivates.

    Deliberately a small, fixed taxonomy — extending it is a considered product
    decision (it reshapes progression), never ad-hoc data entry.
    """

    WISDOM = "wisdom"
    COURAGE = "courage"
    TEMPERANCE = "temperance"
    JUSTICE = "justice"
    DISCIPLINE = "discipline"
    COMPASSION = "compassion"


@dataclass(frozen=True)
class Virtue(ValueObject):
    """A measured standing in a single virtue.

    ``score`` is a bounded cultivation level (e.g. 0..100) reflecting how strongly
    the user currently embodies this virtue, derived from their actions over time.
    Decay toward the mean is applied by the Progression service, not here.

    Invariants (deferred): ``score`` within its declared bounds.
    """

    kind: VirtueKind
    score: float

    def __post_init__(self) -> None:
        # TODO(domain): enforce score bounds once VIRTUE_SYSTEM.md is finalised.
        ...
