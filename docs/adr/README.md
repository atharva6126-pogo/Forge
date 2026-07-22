# Architecture Decision Records

> **See also:** [../SYSTEM_ARCHITECTURE](../SYSTEM_ARCHITECTURE.md) · [../CORE_PRINCIPLES](../CORE_PRINCIPLES.md) · [.claude/documentation.md](../../.claude/documentation.md)

An **ADR** captures one significant decision: the context that forced it, what we
chose, and what it costs us. Forge is a five-year-plus product — six months from
now, _why_ must be as recoverable as _what_. Without these records, future
maintainers (human or AI) re-litigate settled questions or, worse, silently
undo a deliberate trade-off.

## Index

| #                                                  | Title                                                  | Status   |
| -------------------------------------------------- | ------------------------------------------------------ | -------- |
| [0001](./0001-record-architecture-decisions.md)    | Record architecture decisions                          | Accepted |
| [0002](./0002-monorepo-tooling.md)                 | Monorepo tooling: pnpm + Turborepo + a Makefile seam   | Accepted |
| [0003](./0003-python-uv.md)                        | uv for Python dependency and workspace management      | Accepted |
| [0004](./0004-ai-ml-package-layout.md)             | AI/ML as port packages with optional heavy extras      | Accepted |
| [0005](./0005-proprietary-license.md)              | Proprietary (UNLICENSED) licensing                     | Accepted |
| [0006](./0006-ddd-and-dependency-rule.md)          | DDD with a pure domain and the Dependency Rule         | Accepted |
| [0007](./0007-postgresql-pgvector.md)              | PostgreSQL + pgvector as the single datastore          | Accepted |
| [0008](./0008-domain-vs-persistence-separation.md) | Separate domain and persistence models                 | Accepted |
| [0009](./0009-config-validation-both-edges.md)     | Validate configuration at both edges                   | Accepted |
| [0010](./0010-polyglot-git-hooks.md)               | One hook path for both languages (Husky + lint-staged) | Accepted |

## When to write one

Write an ADR when a decision:

- is **expensive to reverse** (data model, layering, language/tooling choice), or
- **constrains future work** (a rule others must follow), or
- **someone will reasonably question later** ("why not just use X?"), or
- **changes a previous ADR** (supersede it — never edit history).

Do _not_ write one for routine implementation choices that any competent engineer
could change in an afternoon.

Product-shaping decisions count too. If the [virtue taxonomy](../VIRTUE_SYSTEM.md)
or the [XP curve](../XP_SYSTEM.md#the-curve) changes, that is an ADR.

## Process

1. Copy [`template.md`](./template.md) to `NNNN-kebab-title.md` (next number).
2. Draft it with status **Proposed**; open a PR.
3. On merge, set status **Accepted** and add it to the index above.
4. To change a decision, write a **new** ADR that supersedes the old one, and mark
   the old one `Superseded by NNNN`. **Never rewrite an accepted ADR's decision** —
   the record of what we once believed is the point.

## Statuses

`Proposed` · `Accepted` · `Deprecated` · `Superseded by NNNN`
