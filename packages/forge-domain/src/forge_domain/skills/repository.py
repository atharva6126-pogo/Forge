"""Skill repository port."""

from __future__ import annotations

from typing import Protocol

from forge_domain.shared.repository import Repository
from forge_domain.skills.skill import Skill, SkillId


class SkillRepository(Repository[SkillId, Skill], Protocol):
    """Persistence port for the :class:`Skill` aggregate. Adapter in ``forge_core``."""
