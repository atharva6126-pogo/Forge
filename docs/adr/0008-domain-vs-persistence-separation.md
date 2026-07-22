# 0008. Separate domain and persistence models

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering
- **Related:** [0006](./0006-ddd-and-dependency-rule.md)

## Context

[ADR 0006](./0006-ddd-and-dependency-rule.md) establishes that `forge-domain` is
pure. That immediately raises a practical question: SQLAlchemy needs mapped
classes, and the domain cannot import SQLAlchemy. So what, exactly, gets stored?

Two coherent answers exist. The common one is SQLAlchemy's _imperative
(classical) mapping_: keep plain domain classes and map them to tables externally,
so one class is both aggregate and persisted entity. The other is two explicit
models with a translation step.

## Decision

Maintain **two separate models**:

- **Domain model** (`forge-domain`) — aggregates and value objects shaped purely
  by business rules. Defines repository **ports**.
- **Persistence model** (`forge-core/db/models`) — SQLAlchemy declarative classes
  shaped by storage concerns (columns, indexes, nullability, lengths).

Repository **adapters** in `forge-core/db/repositories` translate between them.
Alembic autogenerates migrations from `forge_core.db.base.Base.metadata`. The
domain never sees a row; the ORM never escapes the adapter.

## Rationale

- **Different pressures, different shapes.** A `Quest` aggregate wants rich
  behaviour and guarded transitions; a `quests` row wants an index on
  `(character_id, status, due_at)`. Forcing one class to serve both means one of
  them loses, and it is always the domain.
- **Storage evolution is decoupled from rules.** Denormalising for query
  performance, splitting a table, or caching a derived total should not require
  touching a business rule — and vice versa.
- **No lazy-loading in the domain.** With imperative mapping, the aggregate is
  still a persistent object: accessing an attribute can trigger I/O, and domain
  unit tests start needing a session. Explicit mapping keeps aggregates genuinely
  inert and instantly testable.
- **Value objects map naturally.** `XP`, `Identity`, and `Virtue` are frozen value
  objects that may be stored as columns, JSON, or separate tables depending on
  query needs — a decision that belongs entirely to persistence.
- **Honest about aggregate boundaries.** Rehydrating an aggregate forces us to
  state exactly what belongs inside it.

Serves [E2](../CORE_PRINCIPLES.md#e2--domain-and-persistence-are-separate).

## Alternatives considered

| Option                                          | Why not                                                                                                                                                                                     |
| ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| SQLAlchemy imperative mapping of domain classes | Genuinely elegant and avoids mapper code — but aggregates remain session-bound, lazy loading leaks I/O into domain logic, and the table shape starts influencing the class shape by gravity |
| Active Record (domain classes _are_ ORM models) | Fastest to write; directly violates [0006](./0006-ddd-and-dependency-rule.md); the standard route to calcification                                                                          |
| Pydantic models as a shared middle layer        | Adds a third representation and a third-party dependency without removing any translation                                                                                                   |
| Auto-mapping library                            | Hidden magic, poor errors, and it fails exactly where mapping is interesting ([E3](../CORE_PRINCIPLES.md#e3--explicit-over-implicit))                                                       |

## Consequences

**Positive**

- Domain tests need no database and run in milliseconds.
- Schema and rules evolve independently.
- Aggregate boundaries are explicit and enforced by rehydration.

**Negative / costs accepted**

- **Mapping code is real, tedious, and must be tested.** This is the honest price
  of the architecture; we pay it deliberately, not accidentally.
- Two places change when a concept gains a field.
- Naive mapping can cause N+1 loads — adapters must load whole aggregates
  deliberately.

**Follow-ups**

- Round-trip tests per adapter (aggregate → row → aggregate is lossless).
- Keep mapping in adapters only; never leak an ORM object past the repository.

## Revisit when

Mapping code becomes a dominant maintenance cost across many aggregates — at
which point imperative mapping deserves a genuine re-evaluation via a superseding
ADR.
