# Domain Events

> **Status:** Living document · **Audience:** engineering · **See also:** [DOMAINS](./DOMAINS.md) · [SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md) · [DATABASE](./DATABASE.md)

Events are how Forge stays decoupled. Aggregates guard their own invariants and
announce **facts**; other contexts react. This is what lets `QuestCompleted` move
XP, virtues, skills, and memory without the Quest aggregate knowing any of those
things exist.

## Rules

1. **Past tense, always.** `QuestCompleted`, not `CompleteQuest`. An event is a
   fact that already happened and cannot be rejected.
2. **Named in the ubiquitous language.** If it isn't in the
   [glossary](./DOMAINS.md#ubiquitous-language-glossary), don't invent it here.
3. **Recorded by the aggregate, dispatched by the application.** Aggregates call
   `record_event(...)`; the application layer calls `pull_events()` _after_
   persistence succeeds and only then dispatches. No event escapes for a
   transaction that rolled back.
4. **Minimal, id-bearing payloads.** Carry identifiers and the few values a
   consumer genuinely needs. Consumers re-read aggregates for the rest — fat
   events rot.
5. **Events are not the write model.** Forge is _event-driven_, not
   _event-sourced_. Aggregate state is stored directly; events coordinate. This
   is a deliberate simplification — event sourcing is a large tax we have not
   justified. Revisit via ADR if audit/replay demands it.
6. **Immutable.** Domain events are frozen value objects with an `event_id` and
   a timezone-aware `occurred_at`.

## Catalogue

| Event                 | Emitted by | Meaning                               | Primary consumers                         |
| --------------------- | ---------- | ------------------------------------- | ----------------------------------------- |
| `CharacterCreated`    | Character  | A user's journey began                | Memory, Progression                       |
| `IdentityRedefined`   | Character  | The user rewrote who they're becoming | Memory, Quest generation (AI), Reflection |
| `CharacterLevelledUp` | Character  | An XP threshold was crossed           | Notifications, Reflection, Memory         |
| `QuestCreated`        | Quest      | A quest was drafted (by user or AI)   | —                                         |
| `QuestActivated`      | Quest      | The user committed to a quest         | ML (load/burnout signals)                 |
| `QuestCompleted`      | Quest      | A quest was finished                  | **XP award**, Virtues, Skills, Memory, ML |
| `QuestAbandoned`      | Quest      | An active quest was dropped           | Virtues (friction signal), ML, Memory     |

Planned but not yet modelled (add here _and_ in code together): `QuestExpired`,
`SkillPractised`, `SkillMasteryChanged`, `VirtueShifted`, `SinRecorded`,
`ReflectionCompleted`, `MemoryConsolidated`.

## The central flow

`QuestCompleted` is the hinge of the whole product — nearly every subsystem hangs
off it:

```mermaid
sequenceDiagram
    participant U as User
    participant API as apps/api
    participant Q as Quest (aggregate)
    participant Bus as Event dispatcher
    participant C as Character
    participant S as Skill
    participant M as Memory

    U->>API: complete quest
    API->>Q: quest.complete()
    Q-->>Q: guard transition, record QuestCompleted
    API->>API: persist quest (transaction commits)
    API->>Bus: dispatch(quest.pull_events())
    Bus->>C: award XP (virtue-weighted)
    C-->>C: may record CharacterLevelledUp
    Bus->>S: advance skill mastery
    Bus->>M: write episodic memory + embedding
```

Note the ordering: **persist, then dispatch**. Cross-aggregate consistency is
_eventual_ by design — see [DOMAINS → Why these boundaries](./DOMAINS.md#why-these-boundaries).

## Delivery & reliability

At scaffold time events are dispatched in-process. Because "persist then
dispatch" has a crash window, the intended production path is the **transactional
outbox**: events are written in the same transaction as the aggregate, then
relayed (via Redis) to handlers with at-least-once delivery.

**Therefore handlers must be idempotent** — keyed on `event_id`. Awarding XP
twice for one quest would directly violate
[honest measurement](./CORE_PRINCIPLES.md#p2--honest-measurement).

The outbox is not built yet; it is tracked in [MILESTONES](./MILESTONES.md) and
should be recorded as an ADR when implemented.
