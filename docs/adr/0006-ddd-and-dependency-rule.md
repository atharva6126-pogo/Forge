# 0006. Domain-Driven Design with a pure domain and the Dependency Rule

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering / product owner

## Context

Forge's differentiator is a **model**: virtues, sins, quests, XP, progression,
identity, growth — and the rules connecting them. That model will be refined
continuously for years. Meanwhile, everything around it is comparatively
disposable: web frameworks change, ORMs change, and AI providers change fastest
of all.

The default way products get built is framework-first: SQLAlchemy models with
business logic in methods, rules in FastAPI route handlers, decisions embedded in
prompt strings. It is fast initially and it is why most products become impossible
to change after two years — the rules are inseparable from the infrastructure
that happened to be fashionable when they were written.

This is the single most expensive decision to get wrong, and the hardest to
retrofit.

## Decision

Adopt **Domain-Driven Design** with **Clean Architecture's Dependency Rule**.

`packages/forge-domain` is a **pure** package with **zero third-party runtime
dependencies**. It must never import pydantic, SQLAlchemy, FastAPI, OpenAI,
Anthropic, or any outer-layer Forge package.

Dependencies point strictly inward:

```
forge-domain  ←  forge-core  ←  forge-ai / forge-ml  ←  apps/api
```

The domain contains aggregates (`Character`, `Quest`, `Skill`), value objects
(`Identity`, `Virtue`, `Sin`, `XP`, `Level`, `Growth`), domain events, domain
services (`Progression`), and repository **ports**.

Enforced three ways:

1. `packages/forge-domain/tests/test_purity.py` — AST-scans every domain source
   file for banned import roots.
2. A Ruff `banned-api` rule scoped to the domain package.
3. Code review (PR template checklist).

## Rationale

- **The rules outlive the tooling.** Swapping Postgres, FastAPI, or an AI vendor
  becomes an adapter rewrite, not a product rewrite.
- **The rules are testable in isolation** — no database, no network, no fixtures.
  Domain tests run in milliseconds, which is what makes it realistic to encode
  genuinely intricate progression rules.
- **The model becomes explicit.** Aggregate boundaries force us to answer "what
  must be consistent with what?" — the question that determines whether the system
  scales.
- **Ubiquitous language.** Code, docs, and conversation share one vocabulary
  ([DOMAINS](../DOMAINS.md#ubiquitous-language-glossary)).
- **Executable, not aspirational.** Most "clean architecture" degrades because
  nothing enforces it. The purity test means a violation fails CI.

Serves [E1](../CORE_PRINCIPLES.md#e1--the-dependency-rule) and
[E2](../CORE_PRINCIPLES.md#e2--domain-and-persistence-are-separate).

## Alternatives considered

| Option                                   | Why not                                                                                                                                              |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Framework-first (models + service layer) | Fastest to start, and the reason mature products calcify. Rules end up in ORM classes and route handlers                                             |
| Pydantic models as domain objects        | Tempting — but couples the domain to a validation library's lifecycle, and pydantic's semantics (coercion, serialisation) leak into business meaning |
| Hexagonal without the purity guard       | Same intent, but architecture that isn't enforced erodes within months                                                                               |
| Event sourcing                           | Excellent auditability; a large complexity tax we cannot yet justify. See [EVENTS](../EVENTS.md) — we are event-_driven_, not event-_sourced_        |

## Consequences

**Positive**

- Business rules are permanent, portable, and fast to test.
- Infrastructure choices are genuinely reversible.
- New engineers and AI agents can read the domain to learn the product.

**Negative / costs accepted**

- **Mapping code.** Translating aggregates ↔ ORM rows is real, boring work
  ([0008](./0008-domain-vs-persistence-separation.md)).
- **More indirection.** A simple read touches a port, an adapter, and a mapper.
- **Discipline required.** The tempting shortcut ("just import the ORM here") is
  always available; the purity test exists precisely because willpower isn't enough.
- No pydantic in the domain means hand-written validation in `__post_init__`.

**Follow-ups**

- Keep [DOMAINS](../DOMAINS.md) synchronised with the domain packages — divergence
  is a bug in one of them.

## Revisit when

The mapping overhead demonstrably outweighs the flexibility — realistically, only
if Forge stops being a long-lived product.
