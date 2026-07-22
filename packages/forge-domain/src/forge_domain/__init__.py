"""Forge domain model — the pure core of the system.

This package expresses Forge's business concepts (Character, Virtues, Sins,
Skills, Quests, XP, Progression, Identity, Growth) using Domain-Driven Design.
It depends on nothing but the Python standard library so that the rules of the
product remain independent of frameworks, databases, and AI providers.

Layering (dependencies point inward — nothing here imports an outer layer):

    forge_domain  <-  forge_core  <-  forge_ai / forge_ml  <-  apps/api

See docs/DOMAINS.md and docs/adr/0006-ddd-and-dependency-rule.md.
"""

from __future__ import annotations

__all__ = ["__version__"]

__version__ = "0.0.0"
