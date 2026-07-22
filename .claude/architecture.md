# Architecture rules

> Full context: [`docs/SYSTEM_ARCHITECTURE.md`](../docs/SYSTEM_ARCHITECTURE.md) ·
> [`docs/adr/0006`](../docs/adr/0006-ddd-and-dependency-rule.md) ·
> [`docs/adr/0008`](../docs/adr/0008-domain-vs-persistence-separation.md)

## The Dependency Rule — non-negotiable

```
forge-domain  ←  forge-core  ←  forge-ai / forge-ml  ←  apps/api
```

Dependencies point **inward only**. Nothing inner may import anything outer.

### `forge-domain` is pure

It must **never** import: `pydantic`, `sqlalchemy`, `fastapi`, `alembic`,
`openai`, `anthropic`, `httpx`, `redis`, `torch`, `sklearn`, `xgboost`, `numpy`,
`pandas`, or `forge_core` / `forge_ai` / `forge_ml` / `forge_api`.

Enforced by `packages/forge-domain/tests/test_purity.py` (AST scan) and a Ruff
banned-api rule. **If that test fails, fix the import — never the test.**

Only the standard library is allowed in the domain.

## Where code goes

| You are writing                                 | It belongs in                                 |
| ----------------------------------------------- | --------------------------------------------- |
| A business rule, invariant, or state transition | `forge-domain`                                |
| A value object / aggregate / domain event       | `forge-domain`                                |
| A repository **interface** (port)               | `forge-domain`                                |
| A repository **implementation** (adapter)       | `forge-core/db/repositories`                  |
| An ORM table                                    | `forge-core/db/models`                        |
| Settings, logging                               | `forge-core`                                  |
| An LLM/embedding adapter                        | outside `forge-ai` ports; wired in `apps/api` |
| HTTP routes, DI wiring                          | `apps/api`                                    |
| React components                                | `apps/web` (or `packages/ui` if shared)       |

**Test:** if you're about to put an `if` that encodes a product rule into a route
handler or an ORM method, stop. It belongs in an aggregate.

## Aggregates

Current roots: `Character`, `Quest`, `Skill`. Rules:

- One transaction changes **one** aggregate.
- Reference other aggregates **by id**, never by object.
- Aggregates guard their own invariants — no invalid state, ever.
- State changes `record_event(...)`; the application `pull_events()` **after**
  persistence commits, then dispatches.
- Cross-aggregate consistency is **eventual**, via domain events.

## Events

Past tense, minimal id-bearing payloads, immutable. Handlers must be
**idempotent** (keyed on `event_id`) — at-least-once delivery is the target.
Catalogue and rules: [`docs/EVENTS.md`](../docs/EVENTS.md).

Forge is event-**driven**, not event-**sourced**. Don't introduce event sourcing
without an ADR.

## Domain ↔ persistence

Two models, translated by adapters. The domain never sees an ORM object; the ORM
never escapes a repository. Mapping code is expected and must be tested
([`docs/adr/0008`](../docs/adr/0008-domain-vs-persistence-separation.md)).

## Configuration

Validated at both edges — `forge_core.config.Settings` (backend),
`apps/web/env.mjs` (frontend). **Never read `os.environ` or `process.env`
directly in application code** ([`docs/adr/0009`](../docs/adr/0009-config-validation-both-edges.md)).

## Known gaps — do not assume these exist

No auth · no transactional outbox · no background worker · no observability
stack. Listed in [`docs/SYSTEM_ARCHITECTURE.md`](../docs/SYSTEM_ARCHITECTURE.md#known-gaps).

## Changing the architecture

Write an ADR **first**. Don't refactor across a layer boundary because it seems
tidier — the boundaries are load-bearing and deliberately inconvenient.
