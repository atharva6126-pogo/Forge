# Contributing to Forge

Forge is a **proprietary** project ([LICENSE](./LICENSE)) and is not currently
open to outside contributions. This guide is for maintainers and anyone granted
access.

## Prerequisites

| Tool   | Version                      | Notes                                 |
| ------ | ---------------------------- | ------------------------------------- |
| Node   | 22 (see `.nvmrc`)            |                                       |
| pnpm   | via Corepack                 | `corepack enable`                     |
| Python | 3.13 (see `.python-version`) |                                       |
| uv     | latest                       | [install](https://docs.astral.sh/uv/) |
| Docker | with Compose                 | for Postgres + Redis                  |

## Setup

```bash
git clone <repo> && cd forge
make install      # pnpm install + uv sync + git hooks
make docker-up    # Postgres (pgvector) + Redis
make dev          # run web + api
```

Copy the env templates you need:

```bash
cp apps/api/.env.example apps/api/.env
cp apps/web/.env.example apps/web/.env.local
```

## Before you write code

Read, in this order:

1. [`docs/VISION.md`](./docs/VISION.md) — what Forge is for.
2. [`docs/CORE_PRINCIPLES.md`](./docs/CORE_PRINCIPLES.md) — the commitments.
3. [`.claude/architecture.md`](./.claude/architecture.md) — the layering rules.
4. The subsystem doc for whatever you're touching
   ([documentation map](./docs/README.md)).

**`docs/` is the source of truth.** Implement what it specifies; if code and docs
disagree, that's a bug worth raising.

## The rules that get PRs rejected

1. **Breaking the Dependency Rule.** `forge-domain` imports nothing third-party;
   dependencies point inward only.
2. **Business rules outside the domain** — in a route handler, an ORM method, or
   a prompt string.
3. **Inventing product rules.** If a constant isn't in the docs, it isn't decided.
   Ask.
4. **Silent design changes.** Significant decisions need an
   [ADR](./docs/adr/README.md), written first.
5. **Docs not updated** alongside behaviour they describe.

## Workflow

```bash
git switch -c feat/quest-lifecycle
# ... work ...
make lint && make type-check && make test
git commit -m "feat(domain): enforce quest lifecycle transitions"
```

- Conventional Commits are enforced by a `commit-msg` hook.
- Hooks run ESLint/Prettier on staged TS and Ruff/Black on staged Python.
- Fill in the PR template; both CI jobs (`web`, `python`) must pass.

Details: [`.claude/git-workflow.md`](./.claude/git-workflow.md).

## Testing

```bash
make test                            # everything
uv run pytest packages/forge-domain  # domain only (fast, no I/O)
pnpm --filter @forge/web test        # web unit tests
```

Strategy: [`.claude/testing.md`](./.claude/testing.md).

## Useful commands

```bash
make help          # list all targets
make format        # Prettier + Black
make type-check    # tsc + mypy
make clean         # remove build artifacts and caches
```

## Security

Never report a vulnerability in a public issue — see [SECURITY.md](./SECURITY.md).
