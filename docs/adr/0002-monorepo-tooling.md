# 0002. Monorepo tooling: pnpm + Turborepo, with a Makefile seam for Python

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

Forge is a polyglot product: a TypeScript frontend and shared TS packages, plus a
Python backend with domain, infrastructure, AI, and ML packages. They must live in
one repository so that a change spanning the API and the client is one atomic,
reviewable commit.

The problem: JS and Python have entirely separate, mature toolchains, and neither
ecosystem's task runner understands the other. We need one developer experience
without pretending the two ecosystems are the same.

## Decision

- **pnpm workspaces** manage JS/TS packages (`apps/web`, `packages/ui`,
  `packages/config-*`).
- **Turborepo** orchestrates and caches JS/TS tasks (`build`, `lint`,
  `type-check`, `test`).
- **uv** manages the Python workspace ([0003](./0003-python-uv.md)).
- A root **`Makefile`** is the single entry point (`make install`, `make lint`,
  `make test`, `make type-check`), fanning out to both toolchains.

Python packages deliberately have **no `package.json`**; they are invisible to
pnpm and Turbo.

## Rationale

pnpm's content-addressed store and strict, non-flat `node_modules` prevent
phantom dependencies — a package can only import what it declares. Turborepo adds
task orchestration and caching with minimal configuration.

The interesting decision is the **Makefile seam**. The obvious alternative is to
give each Python package a stub `package.json` whose scripts shell out to `uv`,
so `turbo run test` covers everything. We rejected that: it is a lie about the
project structure, it puts Python packages into the pnpm workspace graph where
they do not belong, and it produces confusing failure modes when Turbo caches a
task whose real inputs it cannot see.

A Makefile is honest, universally understood, and costs one extra layer of
indirection.

## Alternatives considered

| Option                                     | Why not                                                                     |
| ------------------------------------------ | --------------------------------------------------------------------------- |
| `package.json` wrappers on Python packages | Dishonest structure; Turbo caches on inputs it can't observe                |
| Nx                                         | More powerful, much heavier; its polyglot support still assumes a Node core |
| Bazel / Pants                              | Genuinely polyglot and genuinely expensive — wrong cost for a small team    |
| Separate repositories                      | Cross-cutting changes become multi-PR dances; shared types drift            |
| npm/yarn workspaces                        | Weaker isolation guarantees than pnpm; no phantom-dep protection            |

## Consequences

**Positive**

- Each ecosystem uses its best-in-class native tooling.
- One memorable command surface (`make …`) regardless of language.
- Turbo caching genuinely speeds up JS CI.

**Negative / costs accepted**

- Two lockfiles (`pnpm-lock.yaml`, `uv.lock`) and two CI jobs.
- No unified task graph — a single command cannot express "build TS, then run a
  Python test that depends on it". We have no such dependency today.
- Contributors must have both toolchains installed.

**Follow-ups**

- CI runs the two ecosystems as parallel jobs.

## Revisit when

We need real cross-language task dependencies or the two-toolchain overhead
starts costing more than a heavier unified build system would.
