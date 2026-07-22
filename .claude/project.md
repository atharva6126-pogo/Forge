# Project overview

## What this is

**Forge** — a Personal Operating System that helps a user improve across
learning, health, discipline, and decision-making using AI, ML, and a
virtue-based progression system. Proprietary; commercial SaaS intent; built to be
maintained for five years or more.

Product intent: [`docs/VISION.md`](../docs/VISION.md) ·
[`docs/PRODUCT_SPECIFICATION.md`](../docs/PRODUCT_SPECIFICATION.md)

## Repository map

```
apps/
  web/                 Next.js 15 · React 19 · Tailwind · shadcn/ui · TanStack Query
  api/                 FastAPI · composition root · Alembic lives here
packages/
  forge-domain/        PURE domain (DDD). ZERO third-party deps.
  forge-core/          Settings · logging · ORM models · repository adapters
  forge-ai/            LLM + embedding PORTS (SDKs are optional extras)
  forge-ml/            Model PORTS (torch/sklearn/xgboost are optional extras)
  ui/                  Shared React primitives (consumed as source)
  config-eslint/       Shared flat ESLint configs
  config-typescript/   Shared tsconfig bases
docs/                  Product + architecture knowledge base — THE SOURCE OF TRUTH
docs/adr/              Architecture Decision Records
.claude/               These instructions
```

## Toolchains

| Concern               | Tool                                         |
| --------------------- | -------------------------------------------- |
| JS packages / tasks   | pnpm workspaces + Turborepo                  |
| Python packages / env | uv workspace, one root `uv.lock`             |
| Unified entry point   | root `Makefile`                              |
| Lint / format (TS)    | ESLint 9 flat config + Prettier              |
| Lint / format (Py)    | Ruff (lint) + Black (format) + mypy strict   |
| Tests                 | Vitest · Playwright · pytest                 |
| Local infra           | Docker Compose — Postgres (pgvector) + Redis |

Why this split: [`docs/adr/0002`](../docs/adr/0002-monorepo-tooling.md),
[`docs/adr/0003`](../docs/adr/0003-python-uv.md).

## Current state — read carefully

The **foundation** is complete. **Features are not.**

- `forge-domain` building blocks (`Entity`, `AggregateRoot`, `ValueObject`,
  `DomainEvent`, `Repository` port, identifiers, errors) are **fully implemented**.
- Concept modules (Character, Quest, Skill, Virtue, Sin, XP, Level, Progression,
  Growth, Identity) are **documented skeletons** — correct structure, invariants
  described in docstrings, rule bodies deferred.
- `apps/api` exposes only `/health`. No migrations exist. `apps/web` is a shell.

Next work: [`docs/MILESTONES.md`](../docs/MILESTONES.md).

## Where decisions live

- **What the product does** → `docs/*.md`
- **Why it is built this way** → `docs/adr/*.md`
- **How to work in this repo** → `.claude/*.md`

If you cannot find a rule in those three places, it has not been decided. Ask.
