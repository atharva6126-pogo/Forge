"""Character aggregate root.

STATUS: documented skeleton — identity/level accessors are real; transition rules
are deferred (see docs/XP_SYSTEM.md, docs/VIRTUE_SYSTEM.md).
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.identity.identity import Identity
from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.identifiers import Identifier


@dataclass(frozen=True, slots=True)
class CharacterId(Identifier):
    """Strongly-typed identifier for a :class:`Character`."""


class Character(AggregateRoot[CharacterId]):
    """The player-character: the digital embodiment of the user.

    Character is the central aggregate of Forge and the consistency boundary
    around the user's :class:`~forge_domain.identity.identity.Identity` and their
    progression standing. Skills and Quests are *separate* aggregates referenced by
    id — Character never contains them, which keeps its boundary small and its
    transactions cheap.

    Responsibilities (rules deferred):
      - Own and evolve the user's Identity.
      - Apply XP awards and expose current progression (delegated to the
        :class:`~forge_domain.progression.progression.Progression` service).
      - Record domain events on meaningful transitions (created, levelled up …).
    """

    def __init__(self, id: CharacterId, identity: Identity) -> None:
        super().__init__(id)
        self._identity = identity

    @property
    def identity(self) -> Identity:
        return self._identity

    def redefine_identity(self, identity: Identity) -> None:
        """Replace the character's Identity (e.g. after a reflection ritual).

        TODO(domain): validate transition and record ``IdentityRedefined``.
        """
        raise NotImplementedError

    def award_xp(self, amount: int) -> None:
        """Grant experience and handle any resulting level-up.

        TODO(domain): delegate to Progression; record ``CharacterLevelledUp`` when
        a threshold is crossed. See docs/XP_SYSTEM.md.
        """
        raise NotImplementedError
