"""Skill aggregate root.

STATUS: documented skeleton. See docs/SKILL_SYSTEM.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.identifiers import Identifier


@dataclass(frozen=True, slots=True)
class SkillId(Identifier):
    """Strongly-typed identifier for a :class:`Skill`."""


class Skill(AggregateRoot[SkillId]):
    """A competence the user is developing (e.g. "Spanish", "Deep Work").

    Skills form trees (prerequisites) and accrue mastery through Quests; mastery
    decays without practice. Skill is its own aggregate so its lifecycle is
    independent of Character transactions.

    Rules deferred: mastery gain/decay curves, prerequisite gating.
    """

    def __init__(self, id: SkillId, name: str) -> None:
        super().__init__(id)
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    def practise(self, intensity: float) -> None:
        """Register practice toward mastery.

        TODO(domain): apply the mastery curve and record a progress event.
        """
        raise NotImplementedError
