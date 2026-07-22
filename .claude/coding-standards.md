# Coding standards

Language-specific detail: [backend.md](./backend.md) · [frontend.md](./frontend.md).
Architecture placement rules: [architecture.md](./architecture.md).

## Universal

- **Match the surrounding code.** Its naming, comment density, and idioms win over
  personal preference.
- **Comment the _why_, not the _what_.** Code says what it does; comments explain
  the decision, the trade-off, or the non-obvious constraint.
- **Names come from the ubiquitous language.** Use the exact terms in
  [`docs/DOMAINS.md`](../docs/DOMAINS.md#ubiquitous-language-glossary) — `Quest`,
  `Virtue`, `standing`, `mastery`, `Growth`. Drift in vocabulary causes real bugs.
- **No dead code, no commented-out code.** Git remembers.
- **No speculative abstraction.** Build for the requirement in front of you.
- **Small, honest units.** A function that needs a paragraph to explain is two
  functions.

## Python

- Python **3.13**, `from __future__ import annotations` at the top of every module.
- **Full type annotations.** mypy runs `strict`; no `Any` without a comment
  justifying it, no bare `# type: ignore` (always give the code).
- Ruff (lint) + Black (format), 88 columns. Never run Ruff's formatter — Black
  owns formatting ([`docs/adr/0010`](../docs/adr/0010-polyglot-git-hooks.md)).
- `src/` layout, absolute imports (`from forge_domain.quests.quest import Quest`).
- Docstrings on every public module, class, and function. For domain skeletons,
  document the **invariants** even when the body is deferred.
- Value objects: frozen dataclasses, validated in `__post_init__`.
- Entities/aggregates: plain classes; identity equality comes from `Entity`.
- Errors: raise from the `DomainError` hierarchy in the domain. Never leak
  provider/DB detail through a domain error.
- Prefer `TODO(domain):` / `TODO(persistence):` with a doc reference over silent
  stubs.

## TypeScript

- **`strict` everywhere**, plus `noUncheckedIndexedAccess`. No `any`; use `unknown`
  and narrow.
- `import type { … }` for type-only imports (enforced by lint).
- Named exports; default exports only where a framework demands it (Next pages,
  configs).
- Prettier owns formatting (100 cols, double quotes, trailing commas).
- Path alias `@/*` → `src/*` inside `apps/web`.
- Zod at every external boundary — API responses are `unknown` until parsed.

## File and naming conventions

| Thing                     | Convention                                       |
| ------------------------- | ------------------------------------------------ |
| Python modules / packages | `snake_case`                                     |
| Python classes            | `PascalCase`                                     |
| TS/TSX components         | `PascalCase` component, `kebab-case.tsx` file    |
| TS functions / vars       | `camelCase`                                      |
| Domain events             | `PascalCase`, **past tense** (`QuestCompleted`)  |
| Test files                | `test_*.py` · `*.test.ts(x)` · `*.spec.ts` (e2e) |
| ADRs                      | `NNNN-kebab-title.md`                            |

## Deferred work

This repo intentionally contains skeletons. When you encounter one:

- **Implement it properly** against the spec in `docs/`, or
- **Leave it** — but never replace a documented skeleton with an invented rule.

If the spec doesn't define a constant (e.g. the XP curve's `B` and `E`), it is
**not decided**. Ask. Do not guess a plausible number — a guessed constant is
indistinguishable from a decided one three months later.

## Before you say you're done

```bash
make lint && make type-check && make test
```

Report results honestly, including failures.
