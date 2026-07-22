"""Domain error hierarchy."""

from __future__ import annotations


class DomainError(Exception):
    """Base class for all domain rule violations.

    Domain errors express broken business invariants (e.g. "a completed quest
    cannot be abandoned"). They are distinct from infrastructure errors and must
    never carry provider or database detail. Outer layers translate them into
    transport concerns such as HTTP status codes.
    """


class InvariantViolationError(DomainError):
    """Raised when an operation would put an aggregate into an invalid state."""


class NotFoundError(DomainError):
    """Raised when a referenced aggregate does not exist."""
