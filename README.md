<div align="center">

# Forge

**A Personal Operating System for deliberate self-improvement.**

Turn who you want to become into a daily, measurable practice —
and find out honestly whether you're becoming that person.

</div>

---

## What it is

Forge helps a single user improve across **learning, health, discipline, and
decision-making** using AI, machine learning, and a virtue-based progression
system.

You declare an **Identity** — who you're becoming. Forge turns it into
**Quests**, rewards progress with **XP** and movement in **Virtues** and
**Skills**, remembers everything in a durable **Memory** system, and reflects an
honest **Growth** trajectory back to you.

```
Identity → Quests → XP · Virtues · Skills → Growth (reflection) → Identity
```

Not a habit tracker, not a task manager, not a chatbot with no memory.
Read [`docs/VISION.md`](./docs/VISION.md) for the full argument.

> **Status:** the engineering foundation is complete; product features are not
> yet built. `forge-domain` holds real DDD machinery with documented skeletons,
> the API serves `/health`, and the web app is a landing shell. See
> [`docs/MILESTONES.md`](./docs/MILESTONES.md).

## Stack

| Layer        | Technology                                                                                 |
| ------------ | ------------------------------------------------------------------------------------------ |
| **Frontend** | Next.js 15 · React 19 · TypeScript · Tailwind · shadcn/ui · TanStack Query · Framer Motion |
| **Backend**  | FastAPI · Python 3.13 · Pydantic · SQLAlchemy 2                                            |
| **Data**     | PostgreSQL + pgvector · Alembic · Redis                                                    |
| **AI / ML**  | Provider-agnostic ports (OpenAI · Anthropic · local) · PyTorch · scikit-learn · XGBoost    |
| **Monorepo** | pnpm · Turborepo · uv                                                                      |
| **Quality**  | ESLint · Prettier · Ruff · Black · mypy · Husky · GitHub Actions                           |
| **Testing**  | Vitest · Playwright · pytest                                                               |

## Architecture in one rule

**Dependencies point inward.**

```
forge-domain  ←  forge-core  ←  forge-ai / forge-ml  ←  apps/api
```

`forge-domain` is **pure** — zero third-party runtime dependencies. No pydantic,
no SQLAlchemy, no FastAPI, no AI SDKs. The business rules that make Forge what it
is stay independent of every framework, database, and vendor around them, so
those can be replaced without rewriting the product. A purity test enforces it in
CI.

Why: [`docs/adr/0006`](./docs/adr/0006-ddd-and-dependency-rule.md).

## Repository layout

```
apps/
  web/                 Next.js client
  api/                 FastAPI — composition root; Alembic lives here
packages/
  forge-domain/        PURE domain (DDD) — zero third-party deps
  forge-core/          Settings · logging · ORM models · repository adapters
  forge-ai/            LLM + embedding ports
  forge-ml/            Model ports
  ui/                  Shared React primitives
  config-eslint/       Shared flat ESLint configs
  config-typescript/   Shared tsconfig bases
docs/                  Product & architecture knowledge base (source of truth)
docs/adr/              Architecture Decision Records
.claude/               Instructions for Claude Code sessions
```

## Getting started

**Prerequisites:** Node 22 (`.nvmrc`), Python 3.13 (`.python-version`),
[uv](https://docs.astral.sh/uv/), Docker with Compose, and Corepack for pnpm.

```bash
git clone <repo> && cd forge

make install      # pnpm install + uv sync + git hooks
make docker-up    # Postgres (pgvector) + Redis
make dev          # web → :3000 · api → :8000/health
```

Environment templates:

```bash
cp apps/api/.env.example apps/api/.env
cp apps/web/.env.example apps/web/.env.local
```

### Common commands

```bash
make help          # list every target
make lint          # ESLint + Ruff
make format        # Prettier + Black
make type-check    # tsc + mypy (strict)
make test          # Vitest + pytest
make clean         # remove build artifacts and caches
```

## Documentation

**[`docs/`](./docs/README.md) is the source of truth** — it defines the product,
and implementation derives from it.

| Start here                                               |                                        |
| -------------------------------------------------------- | -------------------------------------- |
| [VISION](./docs/VISION.md)                               | Why Forge exists                       |
| [CORE_PRINCIPLES](./docs/CORE_PRINCIPLES.md)             | The non-negotiable commitments         |
| [PRODUCT_SPECIFICATION](./docs/PRODUCT_SPECIFICATION.md) | What it does                           |
| [DOMAINS](./docs/DOMAINS.md)                             | The domain model & ubiquitous language |
| [SYSTEM_ARCHITECTURE](./docs/SYSTEM_ARCHITECTURE.md)     | How it's built                         |
| [adr/](./docs/adr/README.md)                             | Why it's built that way                |

Full [documentation map](./docs/README.md#documentation-map).

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md). Conventional Commits are enforced;
`make lint && make type-check && make test` must pass before a PR.

## Security

Report vulnerabilities privately — see [SECURITY.md](./SECURITY.md).

## License

**Proprietary.** Copyright © 2026 Atharva Bhardwaj. All rights reserved.
See [LICENSE](./LICENSE) and [adr/0005](./docs/adr/0005-proprietary-license.md).
