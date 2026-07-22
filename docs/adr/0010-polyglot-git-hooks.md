# 0010. One hook path for both languages (Husky + lint-staged)

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering
- **Related:** [0002](./0002-monorepo-tooling.md)

## Context

Forge needs pre-commit quality gates for **two languages**: ESLint + Prettier for
TypeScript, Ruff + Black for Python. Each ecosystem has its own conventional hook
manager — Husky in JS, the `pre-commit` framework in Python.

Installing both is the obvious move and a genuine trap: two tools competing for
`.git/hooks`, two config files, two installation steps, and contributors unsure
which one rejected their commit. Git supports one `core.hooksPath`; whichever tool
ran its installer last wins.

## Decision

Use **one** hook path: **Husky** (v9) manages git hooks, and **lint-staged**
dispatches per file type — including Python:

```json
{
  "*.{ts,tsx,js,jsx,cjs,mjs}": ["eslint --fix", "prettier --write"],
  "*.{json,md,yaml,yml,css}": ["prettier --write"],
  "*.py": ["uv run ruff check --fix", "uv run black"]
}
```

Plus a `commit-msg` hook running **commitlint** for Conventional Commits.

Python tools are invoked through `uv run`, so they resolve from the locked
workspace environment rather than whatever happens to be on `PATH`.

## Rationale

- **One hook manager, one config, one install step** (`pnpm install` runs
  `prepare` → `husky`). No competition over `core.hooksPath`.
- **lint-staged is language-agnostic** — it matches globs and runs commands. There
  is nothing JS-specific about running `black` on staged `.py` files.
- **Staged-files-only** keeps commits fast; the full sweep lives in `make lint`
  and CI.
- **`uv run` guarantees version parity** with CI, so a hook can't pass locally and
  fail in CI because of a different Ruff version ([0003](./0003-python-uv.md)).
- **Ruff lints, Black formats.** Ruff's formatter is deliberately _not_ enabled —
  running both would mean two tools fighting over the same file. Ruff is
  configured Black-compatible (`E501` delegated to Black).

## Alternatives considered

| Option                                     | Why not                                                                                                                                                     |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Husky + `pre-commit` framework             | Two managers, one `core.hooksPath`; ordering and ownership become genuinely confusing                                                                       |
| `pre-commit` framework only                | Would mean running ESLint/Prettier through it — awkward with pnpm workspaces and flat config, and adds a Python prerequisite for frontend-only contributors |
| No hooks, CI only                          | Correct but slow: contributors discover formatting failures minutes later instead of instantly                                                              |
| Ruff for both lint and format (drop Black) | Very defensible in 2026 — but Black was an explicit stack requirement, and Ruff-format vs Black is a coin-flip we had no reason to re-decide                |

## Consequences

**Positive**

- One place to understand and change the pre-commit contract.
- Identical tool versions locally and in CI.
- Conventional Commits enforced at commit time, so history stays machine-readable.

**Negative / costs accepted**

- Python contributors need Node installed for hooks to run — a real irritation for
  a backend-only developer, accepted for the single-path benefit.
- `uv run` adds slight per-invocation overhead.
- Hooks are bypassable with `--no-verify`; CI remains the real gate.

**Follow-ups**

- Hook files need the executable bit; `make hooks` re-installs them.
- CI re-runs the same checks repo-wide so a bypassed hook cannot land.

## Revisit when

The Node-for-Python-contributors friction becomes a genuine barrier, or Black is
retired in favour of Ruff-format (which would supersede this ADR).
