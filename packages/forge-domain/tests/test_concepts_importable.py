"""Every concept module must import cleanly (skeletons compile and wire up)."""

from __future__ import annotations

import importlib

import pytest

CONCEPT_MODULES = [
    "forge_domain.identity.identity",
    "forge_domain.character.character",
    "forge_domain.character.events",
    "forge_domain.character.repository",
    "forge_domain.virtues.virtue",
    "forge_domain.virtues.sin",
    "forge_domain.skills.skill",
    "forge_domain.skills.repository",
    "forge_domain.quests.quest",
    "forge_domain.quests.events",
    "forge_domain.quests.repository",
    "forge_domain.progression.xp",
    "forge_domain.progression.level",
    "forge_domain.progression.progression",
    "forge_domain.progression.growth",
]


@pytest.mark.parametrize("module_name", CONCEPT_MODULES)
def test_concept_module_imports(module_name: str) -> None:
    assert importlib.import_module(module_name) is not None
