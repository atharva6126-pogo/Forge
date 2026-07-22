"""Tests for the DDD building blocks (the machinery that IS implemented)."""

from __future__ import annotations

import uuid
from dataclasses import dataclass

from forge_domain.shared.aggregate_root import AggregateRoot
from forge_domain.shared.domain_event import DomainEvent
from forge_domain.shared.identifiers import Identifier
from forge_domain.shared.value_object import ValueObject


@dataclass(frozen=True, slots=True)
class _ThingId(Identifier): ...


@dataclass(frozen=True)
class _Money(ValueObject):
    cents: int


@dataclass(frozen=True, kw_only=True)
class _ThingHappened(DomainEvent):
    thing_id: _ThingId


class _Thing(AggregateRoot[_ThingId]):
    def do(self) -> None:
        self.record_event(_ThingHappened(thing_id=self.id))


def test_identifier_generates_and_roundtrips() -> None:
    a = _ThingId()
    b = _ThingId.from_string(str(a))
    assert a == b
    assert isinstance(a.value, uuid.UUID)


def test_identifiers_of_different_types_are_distinct() -> None:
    """Same UUID, different identifier types => not equal.

    mypy statically rejects comparing `_ThingId` to `_OtherId` (non-overlapping
    equality) — which is precisely the protection strongly-typed identifiers
    exist to give. The `object` annotation defeats that static check so the
    runtime behaviour can still be asserted here.
    """
    raw = uuid.uuid4()

    @dataclass(frozen=True, slots=True)
    class _OtherId(Identifier): ...

    other: object = _OtherId(raw)
    assert _ThingId(raw) != other


def test_value_objects_compare_by_value() -> None:
    assert _Money(100) == _Money(100)
    assert _Money(100) != _Money(200)


def test_entities_compare_by_identity_not_attributes() -> None:
    same_id = _ThingId()
    assert _Thing(same_id) == _Thing(same_id)
    assert _Thing(_ThingId()) != _Thing(_ThingId())


def test_aggregate_records_and_pulls_events() -> None:
    thing = _Thing(_ThingId())
    assert not thing.has_pending_events

    thing.do()
    assert thing.has_pending_events

    events = thing.pull_events()
    assert len(events) == 1
    assert events[0].name == "_ThingHappened"
    assert not thing.has_pending_events  # buffer cleared


def test_domain_event_has_identity_and_timestamp() -> None:
    event = _ThingHappened(thing_id=_ThingId())
    assert isinstance(event.event_id, uuid.UUID)
    assert event.occurred_at.tzinfo is not None  # timezone-aware
