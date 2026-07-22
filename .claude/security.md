# Security & privacy practices

Forge stores the most sensitive category of personal data there is: a person's
fears, failures, and self-assessment. Treat every design decision accordingly
([P6](../docs/CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default)).

## Secrets

- **Never commit secrets.** Only `.env.example` templates are tracked; `.env*` is
  gitignored.
- Access config only through `forge_core.config.Settings` or `apps/web/env.mjs` —
  never `os.environ` / `process.env` in application code.
- Server secrets must never reach the client bundle. Only `NEXT_PUBLIC_*` is
  browser-visible, and `@t3-oss/env-nextjs` makes a violation a build error.
- **Never log** API keys, tokens, credentials, connection strings, or raw memory
  content.
- If a secret is exposed: rotate first, then clean history. Rotation is what
  actually matters.

## Memory & user data

- **Minimum necessary context** to any AI provider — never dump the whole memory
  store into a prompt.
- Items flagged **private** are excluded from all provider requests. Verify this
  with a test, not by reading the code.
- Never use user data to train third-party models.
- **Export and delete are first-class features**, not settings-page afterthoughts
  ([`docs/USER_FLOWS.md`](../docs/USER_FLOWS.md#7-data-export--deletion)).
- Deletion means deletion. Consolidation may deprioritise memories; it may never
  silently destroy them
  ([`docs/MEMORY_SYSTEM.md`](../docs/MEMORY_SYSTEM.md#consolidation--forgetting)).

## Input handling

- Validate **all** external input at the boundary: Pydantic DTOs (backend), Zod
  (frontend). Treat everything crossing a boundary as `unknown`.
- **Prompt injection:** user content and retrieved memory are _data_, never
  instructions. Delimit them; never let them override a system prompt or gain
  tool authority.
- SQL only through SQLAlchemy's parameterised constructs — never string
  interpolation.
- Never render unsanitised user content as HTML.

## Multi-tenancy (built for, not yet enforced)

Every user-owned table carries `character_id`, but **there is no auth layer yet**.
When one lands:

- Enforce tenant scoping in the repository layer, not ad hoc in routes.
- Test isolation **adversarially** — assert that account A cannot read account B.
- Never trust a client-supplied identifier for authorisation.

## Dependencies

- Lockfiles committed; installs use `--frozen-lockfile` / `--frozen`.
- CodeQL runs on `main`, PRs, and weekly.
- Review new dependencies before adding: maintenance, licence, transitive weight.
  Prefer the standard library.
- Heavy AI/ML SDKs stay optional extras
  ([`docs/adr/0004`](../docs/adr/0004-ai-ml-package-layout.md)).

## Runtime

- Docker images run **non-root** with multi-stage builds.
- Domain errors never leak provider or database detail to clients — map them at
  the API boundary ([backend.md](./backend.md#errors)).
- Generic client-facing error messages; details go to structured logs.

## Known gaps (do not assume otherwise)

- **No authentication or authorisation.**
- No rate limiting.
- No audit log for sensitive operations.
- No encryption-at-rest configuration beyond the database default.

Tracked in [`docs/MILESTONES.md`](../docs/MILESTONES.md#m10--multi-user--saas-)
and [`docs/SYSTEM_ARCHITECTURE.md`](../docs/SYSTEM_ARCHITECTURE.md#known-gaps).

## Reporting

See [`SECURITY.md`](../SECURITY.md) at the repo root.
