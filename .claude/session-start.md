# Session start — read this first

Orientation checklist for any new Claude Code session in this repository.

## 1. Know what Forge is

A **Personal Operating System**: an AI-native system that turns who a user wants
to become into daily, measurable practice. Commercial SaaS intent, five-year-plus
maintenance horizon. Read [`docs/VISION.md`](../docs/VISION.md) if you have not.

## 2. Know the current state

- The **engineering foundation is complete**: monorepo, tooling, CI, Docker, the
  pure DDD domain skeleton, and the full documentation knowledge base.
- **Application features are NOT built.** `forge-domain` contains documented
  skeletons — real DDD machinery, but concept rule bodies are `...` / `TODO` /
  `NotImplementedError`. The API has only `/health`. The web app is a landing shell.
- Current position and next deliverables: [`docs/MILESTONES.md`](../docs/MILESTONES.md).

## 3. Load the rules that apply to your task

| Task                | Read                                                                               |
| ------------------- | ---------------------------------------------------------------------------------- |
| Anything            | [architecture.md](./architecture.md), [coding-standards.md](./coding-standards.md) |
| Domain rules        | [`docs/DOMAINS.md`](../docs/DOMAINS.md), the relevant system doc                   |
| Backend / API       | [backend.md](./backend.md)                                                         |
| Frontend            | [frontend.md](./frontend.md), [ux.md](./ux.md)                                     |
| Schema / migrations | [database.md](./database.md), [`docs/DATABASE.md`](../docs/DATABASE.md)            |
| LLM / embeddings    | [ai.md](./ai.md), [`docs/AI_ARCHITECTURE.md`](../docs/AI_ARCHITECTURE.md)          |
| Tests               | [testing.md](./testing.md)                                                         |
| Committing          | [git-workflow.md](./git-workflow.md)                                               |
| Docs / decisions    | [documentation.md](./documentation.md)                                             |
| Secrets, auth, data | [security.md](./security.md)                                                       |

## 4. The rules you must never break

1. **`forge-domain` stays pure.** No pydantic, SQLAlchemy, FastAPI, or AI SDK
   imports. Ever. A test enforces it — don't "fix" the test.
2. **Dependencies point inward.** `forge-domain ← forge-core ← forge-ai/ml ← apps/api`.
3. **Docs are the source of truth.** Implement what
   [`docs/`](../docs/) specifies. If the code and the docs disagree, that is a bug —
   raise it, don't silently pick one.
4. **Significant decisions become ADRs** ([`docs/adr/`](../docs/adr/)), not silent
   design changes.
5. **Never invent product rules.** If the XP curve constants aren't specified,
   they aren't decided. Ask; don't guess a number into existence.

## 5. Verify before you claim

```bash
make lint && make type-check && make test
```

Report honestly what passed and what didn't. Never describe unrun work as done.

## 6. Useful commands

```bash
make help          # all targets
make install       # pnpm install + uv sync + hooks
make dev           # run apps
make docker-up     # Postgres (pgvector) + Redis
```
