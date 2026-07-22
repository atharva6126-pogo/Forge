"""Shared DDD building blocks.

Unlike the concept modules (which are documented skeletons awaiting their rules),
everything in this subpackage is fully implemented — it is architecture, not
business logic.
"""

from __future__ import annotations

from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.domain_event import DomainEvent
from forge_domain.shared.entity import Entity
from forge_domain.shared.errors import (
    DomainError,
    InvariantViolationError,
    NotFoundError,
)
from forge_domain.shared.identifiers import Identifier
from forge_domain.shared.repository import Repository
from forge_domain.shared.value_object import ValueObject

__all__ = [
    "AggregateRoot",
    "DomainError",
    "DomainEvent",
    "Entity",
    "Identifier",
    "InvariantViolationError",
    "NotFoundError",
    "Repository",
    "ValueObject",
]
