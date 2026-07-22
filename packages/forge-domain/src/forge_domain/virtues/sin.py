"""Sin value object and taxonomy.

STATUS: documented skeleton. See docs/VIRTUE_SYSTEM.md.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from forge_domain.shared.value_object import ValueObject


class SinKind(Enum):
    """Counter-virtues — recurring patterns that erode progression."""

    SLOTH = "sloth"
    GLUTTONY = "gluttony"
    WRATH = "wrath"
    PRIDE = "pride"
    ENVY = "envy"
    GREED = "greed"
    LUST = "lust"


@dataclass(frozen=True)
class Sin(ValueObject):
    """A recorded lapse that counteracts virtue cultivation.

    ``severity`` scales the penalty applied during progression. Modelled as a value
    object because a lapse is a fact about a moment, not an entity with a lifecycle.

    Invariants (deferred): ``severity`` within its declared bounds.
    """

    kind: SinKind
    severity: float

    def __post_init__(self) -> None:
        # TODO(domain): enforce severity bounds once VIRTUE_SYSTEM.md is finalised.
        ...
