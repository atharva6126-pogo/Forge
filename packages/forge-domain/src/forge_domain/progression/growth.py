"""Growth value object.

STATUS: documented skeleton. See docs/PRODUCT_SPECIFICATION.md, docs/VIRTUE_SYSTEM.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.shared.value_object import ValueObject


@dataclass(frozen=True)
class Growth(ValueObject):
    """A snapshot of directional change across virtues/skills over a period.

    Growth is what Forge ultimately reports back to the user: not a raw score but a
    *trajectory* — "are you becoming who you said you wanted to be?". It is computed
    by outer analytics from domain history and modelled here so the whole system
    shares one word for it (ubiquitous language).

    Invariants (deferred): ``period_days > 0``.
    """

    period_days: int
    net_virtue_delta: float

    def __post_init__(self) -> None:
        # TODO(domain): enforce period_days > 0.
        ...
