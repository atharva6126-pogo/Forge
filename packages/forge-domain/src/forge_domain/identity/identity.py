"""Identity value object.

STATUS: documented skeleton. Structure and invariants are described; the rule
bodies are deferred to feature work (see docs/VIRTUE_SYSTEM.md, docs/USER_FLOWS.md).
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.shared.value_object import ValueObject


@dataclass(frozen=True)
class Identity(ValueObject):
    """The user's self-declared sense of who they are becoming.

    Identity is the aspirational anchor of the entire system: quests, virtues and
    growth are all judged against "the person the user is trying to become"
    (identity-based change, cf. *Atomic Habits*). It is a value object owned by the
    :class:`~forge_domain.character.character.Character` aggregate and is replaced
    wholesale during a reflection ritual rather than mutated in place.

    Invariants (to enforce once specified):
      - ``statement`` is non-empty and length-bounded.
      - ``core_values`` is a non-empty, de-duplicated set.
    """

    statement: str
    core_values: frozenset[str]

    def __post_init__(self) -> None:
        # TODO(domain): enforce invariants (non-empty statement, bounded length,
        # non-empty core_values) once the product rules are specified.
        ...
