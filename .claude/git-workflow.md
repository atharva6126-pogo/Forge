# Git workflow

Enforcement rationale: [`docs/adr/0010`](../docs/adr/0010-polyglot-git-hooks.md)

## Branches

- `main` is always releasable and always green.
- Work on short-lived branches: `feat/quest-lifecycle`, `fix/xp-rounding`,
  `docs/memory-retrieval`, `chore/bump-deps`.
- Rebase on `main` before opening a PR; keep history linear.
- **Never commit directly to `main`** unless explicitly asked.

## Commits — Conventional Commits (enforced)

```
<type>(<scope>): <subject>
```

Enforced by commitlint on the `commit-msg` hook.

**Types:** `feat` · `fix` · `docs` · `refactor` · `test` · `chore` · `ci` ·
`build` · `perf` · `style` · `revert`

**Scopes:** `web` · `api` · `domain` · `core` · `ai` · `ml` · `ui` · `config` ·
`docs` · `ci` · `deps` · `repo`

```
feat(domain): enforce quest lifecycle transitions
fix(api): map InvariantViolationError to 409
docs(adr): record pgvector decision
```

Rules: imperative mood, lowercase subject, no trailing period, ≤72 chars.
Breaking changes use `!` and a `BREAKING CHANGE:` footer.

**Write one logical change per commit.** A commit that touches the domain, the
schema, and the UI for three unrelated reasons cannot be reviewed or reverted.

## Hooks

| Hook         | Runs                                                                            |
| ------------ | ------------------------------------------------------------------------------- |
| `pre-commit` | `lint-staged` — ESLint + Prettier on staged TS/JS, Ruff + Black on staged `.py` |
| `commit-msg` | commitlint                                                                      |

Installed by `pnpm install` (`prepare` → `husky`) or `make hooks`.

Hooks are staged-files-only and fast. **Do not use `--no-verify`** to dodge them —
CI runs the same checks repo-wide, so you only delay the failure.

## Pull requests

- Title follows Conventional Commits (it becomes the squash-merge subject).
- Fill in the PR template, including the architecture checklist.
- Keep PRs small and single-purpose.
- CI must be green: both the `web` and `python` jobs.

Before opening:

```bash
make lint && make type-check && make test
```

## What must never be committed

- Real `.env` files, API keys, tokens, credentials (only `.env.example`).
- `node_modules/`, `.venv/`, build output, caches.
- Large binaries.
- Commented-out code or debug prints.

Lockfiles (`pnpm-lock.yaml`, `uv.lock`) **are** committed — they are the
reproducibility guarantee.

## Agent-specific

- **Commit only when asked.** Don't create commits as a side effect of finishing a
  task.
- If asked to commit while on `main`, create a branch first.
- Never force-push a shared branch; never rewrite published history.
- Never amend or revert someone else's commit without being asked.
