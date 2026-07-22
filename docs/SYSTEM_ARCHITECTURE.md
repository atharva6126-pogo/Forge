# System Architecture

> **Status:** Living document · **Audience:** engineering · **See also:** [DOMAINS](./DOMAINS.md) · [DATABASE](./DATABASE.md) · [EVENTS](./EVENTS.md) · [adr/](./adr/)

How Forge is built, and why. The product model lives in [DOMAINS](./DOMAINS.md);
this document covers the technical structure that hosts it.

## The governing rule

**Dependencies point inward.** Nothing in an inner layer may import an outer one.

```mermaid
flowchart LR
    subgraph L0["forge-domain — pure"]
        D["Aggregates · Value objects<br/>Domain events · Repository PORTS"]
    end
    subgraph L1["forge-core — infrastructure"]
        C["Settings · Logging<br/>ORM models · Repository ADAPTERS"]
    end
    subgraph L2["forge-ai / forge-ml — adapters"]
        A["LLM & embedding ports<br/>Model ports"]
    end
    subgraph L3["apps/api — composition root"]
        R["FastAPI · DI wiring · HTTP"]
    end
    R --> A --> C --> D
```

`forge-domain` has **zero third-party runtime dependencies**. It never imports
pydantic, SQLAlchemy, FastAPI, OpenAI, or Anthropic. This is enforced three ways:

1. a static **purity test** (`packages/forge-domain/tests/test_purity.py`) that
   AST-scans every source file,
2. a **Ruff banned-imports** rule scoped to the domain package,
3. code review (the PR checklist).

Rationale in [adr/0006](./adr/0006-ddd-and-dependency-rule.md); the
domain/persistence split in [adr/0008](./adr/0008-domain-vs-persistence-separation.md).

**Why so strict?** Forge is a five-year product whose differentiator is the
virtue/progression model. Frameworks, databases, and especially AI vendors will
change underneath it. Keeping the rules free of them means those swaps are
adapter rewrites, not product rewrites.

## Repository layout

```
forge/
├── apps/
│   ├── web/            Next.js client (App Router, Tailwind, shadcn/ui)
│   └── api/            FastAPI — composition root; Alembic lives here
├── packages/
│   ├── forge-domain/   PURE domain (DDD) — no third-party deps
│   ├── forge-core/     Settings · logging · ORM models · repo adapters
│   ├── forge-ai/       LLM + embedding ports (SDKs are optional extras)
│   ├── forge-ml/       Model ports (torch/sklearn/xgboost are optional extras)
│   ├── ui/             Shared React primitives (consumed as source)
│   ├── config-eslint/  Shared flat ESLint configs
│   └── config-typescript/ Shared tsconfig bases
└── docs/               This knowledge base (source of truth)
```

## Polyglot tooling

Two toolchains, one developer surface:

- **Turborepo + pnpm** orchestrate and cache all JS/TS work.
- **uv** manages the Python workspace with a single root `uv.lock`.
- A root **`Makefile`** fans out to both (`make lint`, `make test`, …) so nobody
  has to remember which tool owns which language.

We deliberately did **not** bolt fake `package.json` wrappers onto Python
packages just to force everything through Turbo — see
[adr/0002](./adr/0002-monorepo-tooling.md) and [adr/0003](./adr/0003-python-uv.md).

## Request lifecycle

```mermaid
sequenceDiagram
    participant B as Browser (Next.js)
    participant API as FastAPI route
    participant APP as Application service
    participant REPO as Repository adapter
    participant DB as Postgres (pgvector)
    participant BUS as Event dispatcher

    B->>API: HTTP + validated payload
    API->>APP: call use case (DI-provided deps)
    APP->>REPO: load aggregate (via PORT)
    REPO->>DB: SELECT
    REPO-->>APP: domain aggregate (ORM mapped away)
    APP->>APP: aggregate enforces invariants, records events
    APP->>REPO: save aggregate
    REPO->>DB: INSERT/UPDATE (commit)
    APP->>BUS: dispatch(pull_events())
    API-->>B: response DTO
```

Key points: routes are thin; **rules run inside aggregates**; the ORM never
escapes the repository adapter; events dispatch only after commit
([EVENTS](./EVENTS.md#delivery--reliability)).

## Runtime topology

```mermaid
flowchart TB
    U["Browser"] --> W["Next.js (apps/web)"]
    W -->|"REST/JSON"| A["FastAPI (apps/api)"]
    A --> P[("PostgreSQL + pgvector")]
    A --> R[("Redis — cache · queue")]
    A -.->|"ports"| L["LLM providers<br/>OpenAI · Anthropic · local"]
    A -.->|"ports"| M["ML models"]
```

Locally this is `docker-compose.yml`: Postgres (`pgvector/pgvector:pg16`) and
Redis run as containers; the apps run on the host with hot reload. Both app
images build multi-stage and run **non-root**; Next uses `standalone` output.

## Cross-cutting concerns

| Concern           | Approach                                                     | Where                                                                                            |
| ----------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------------------------ |
| **Configuration** | Validated at both edges; fail fast at boot/build             | `forge_core.config`, `apps/web/env.mjs` — [adr/0009](./adr/0009-config-validation-both-edges.md) |
| **Logging**       | Stdlib structured logging; JSON in production                | `forge_core.logging`                                                                             |
| **Persistence**   | SQLAlchemy 2.0 async; Alembic against `Base.metadata`        | `forge_core.db`, `apps/api/alembic`                                                              |
| **Errors**        | `DomainError` hierarchy; outer layers map to HTTP            | `forge_domain.shared.errors`                                                                     |
| **AI/ML**         | Vendor-neutral ports; adapters wired at composition root     | [AI_ARCHITECTURE](./AI_ARCHITECTURE.md), [ML_ARCHITECTURE](./ML_ARCHITECTURE.md)                 |
| **Auth**          | Not built. Single-user today; user-scoped data model already | [ROADMAP](./ROADMAP.md)                                                                          |

## Known gaps

Recorded honestly rather than hidden. Each should become an ADR when addressed:

- **No authentication/authorisation yet** — the data model is user-scoped, but
  there is no identity provider or session handling.
- **No transactional outbox** — events dispatch in-process; see
  [EVENTS](./EVENTS.md#delivery--reliability).
- **No background worker** — quest expiry, embeddings, and ML inference will need
  one (Redis-backed).
- **No observability stack** — logs only; no tracing or metrics.
- **Single Postgres, no read replicas** — correct for now, revisit at scale.
