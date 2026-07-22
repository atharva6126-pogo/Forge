# 0003. uv for Python dependency and workspace management

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

The Python side of Forge is five packages (`forge-domain`, `forge-core`,
`forge-ai`, `forge-ml`, `forge-api`) that depend on each other in a strict inward
chain. We need:

- a **workspace** concept so intra-repo dependencies resolve locally, not from PyPI,
- a **single lockfile** covering the whole graph for reproducible builds,
- **fast, cached installs** in CI and Docker,
- interpreter version pinning.

Historically this meant stitching together `pip`, `venv`, `pip-tools`, and a
custom Makefile, or adopting Poetry and accepting slow resolution.

## Decision

Use **uv** (Astral) for all Python dependency, workspace, and environment
management:

- root `pyproject.toml` declares `[tool.uv.workspace]` members,
- `[tool.uv.sources]` resolves internal packages from the workspace,
- one root **`uv.lock`** locks the entire graph,
- `[dependency-groups] dev` holds shared tooling,
- `.python-version` pins the interpreter.

## Rationale

- **One tool** replaces pip + venv + pip-tools + pyenv, so there is one mental
  model and one failure surface.
- **Speed**: resolution and installs are an order of magnitude faster than
  Poetry/pip, which matters most in CI and Docker layers.
- **First-class workspaces** map exactly onto our layered packages, which is
  precisely what makes the [Dependency Rule](./0006-ddd-and-dependency-rule.md)
  expressible in packaging rather than only in convention.
- **Same vendor as Ruff**, already our linter — consistent behaviour and config
  conventions ([E3](../CORE_PRINCIPLES.md#e3--explicit-over-implicit)).
- Standards-based: PEP 621 metadata, PEP 735 dependency groups. If uv disappeared,
  the `pyproject.toml` files remain portable.

## Alternatives considered

| Option                 | Why not                                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------------------- |
| Poetry                 | Mature and well-known, but slower resolution and historically awkward with PEP 621 and monorepo path deps |
| pip + requirements.txt | No real lockfile guarantees, no workspace concept, manual venv juggling                                   |
| PDM                    | Capable and standards-friendly, but a smaller ecosystem and no compelling advantage over uv               |
| Hatch                  | Good project/env manager, weaker as a resolver/locker for a workspace                                     |
| Rye                    | Effectively superseded by uv from the same vendor                                                         |

## Consequences

**Positive**

- One reproducible `uv.lock` for every Python package and app.
- Very fast CI and Docker builds (`uv sync --frozen`).
- `uv run <tool>` gives every contributor identical tool versions.

**Negative / costs accepted**

- uv is younger than Poetry; breaking changes are more likely.
- Contributors must install uv (one command, but a new prerequisite).
- Some CI/IDE integrations still assume pip or Poetry.

**Follow-ups**

- CI uses `astral-sh/setup-uv` with caching.
- Docker builds use `uv sync --frozen --no-dev --package forge-api`.

## Revisit when

uv's release cadence destabilises our builds, or a standards-track workspace
solution lands in packaging tooling generally.
