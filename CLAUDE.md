# Forge — instructions for Claude Code

**Forge** is a Personal Operating System: an AI-native system that turns who a
user wants to become into daily, measurable practice. Proprietary, commercial
SaaS intent, five-year-plus maintenance horizon.

## Start here

👉 **[`.claude/session-start.md`](./.claude/session-start.md)** — orientation
checklist for every new session.

## The five rules

1. **`forge-domain` is pure.** No `pydantic`, `sqlalchemy`, `fastapi`, or AI SDK
   imports — ever. A purity test enforces it; fix the import, never the test.
2. **Dependencies point inward:**
   `forge-domain ← forge-core ← forge-ai/forge-ml ← apps/api`.
3. **[`docs/`](./docs/) is the source of truth.** Implement what it specifies. If
   code and docs disagree, that's a bug — surface it.
4. **Significant decisions become [ADRs](./docs/adr/)**, never silent design
   changes. If you think a decision should change, say so and propose an ADR.
5. **Never invent product rules.** If a constant isn't specified, it isn't
   decided. Ask — don't guess a plausible number into existence.

## Current state

The **engineering foundation is complete**. **Features are not.** `forge-domain`
holds real DDD machinery with documented skeletons for the concepts; the API
serves only `/health`; the web app is a landing shell. Next work:
[`docs/MILESTONES.md`](./docs/MILESTONES.md).

## Instruction files

| File                                                           | Covers                              |
| -------------------------------------------------------------- | ----------------------------------- |
| [`.claude/project.md`](./.claude/project.md)                   | Repo map, toolchains, current state |
| [`.claude/vision.md`](./.claude/vision.md)                     | Product intent in brief             |
| [`.claude/architecture.md`](./.claude/architecture.md)         | Layering, aggregates, events        |
| [`.claude/coding-standards.md`](./.claude/coding-standards.md) | Python + TypeScript conventions     |
| [`.claude/backend.md`](./.claude/backend.md)                   | FastAPI, Pydantic, SQLAlchemy       |
| [`.claude/frontend.md`](./.claude/frontend.md)                 | Next.js, React, Tailwind, Query     |
| [`.claude/database.md`](./.claude/database.md)                 | Schema conventions, migrations      |
| [`.claude/ai.md`](./.claude/ai.md)                             | LLM/ML boundaries and safety        |
| [`.claude/ux.md`](./.claude/ux.md)                             | Interaction and copy principles     |
| [`.claude/testing.md`](./.claude/testing.md)                   | Test strategy                       |
| [`.claude/git-workflow.md`](./.claude/git-workflow.md)         | Branches, commits, PRs              |
| [`.claude/documentation.md`](./.claude/documentation.md)       | Docs and ADR process                |
| [`.claude/security.md`](./.claude/security.md)                 | Secrets, privacy, data handling     |

Documentation map: [`docs/README.md`](./docs/README.md).

## Commands

```bash
make help          # all targets
make install       # pnpm install + uv sync + git hooks
make dev           # run web + api
make docker-up     # Postgres (pgvector) + Redis
make lint && make type-check && make test
```

**Verify before claiming.** Run the checks and report results honestly, including
failures. Never describe unrun work as done.
