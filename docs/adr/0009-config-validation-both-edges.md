# 0009. Validate configuration at both edges

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

Forge reads configuration from the environment on both sides: database and Redis
URLs, AI provider keys, the environment name, and the API base URL for the client.

The default approach — `os.environ.get("DATABASE_URL")` and
`process.env.NEXT_PUBLIC_API_URL` scattered through the code — has a specific,
familiar failure mode: a missing or malformed variable surfaces as an
`AttributeError on None`, or a request to `undefined/api/quests`, deep inside a
user-facing code path, long after deploy, with a useless stack trace.

Misconfiguration should be impossible to deploy, not merely likely to be noticed.

## Decision

Validate configuration **at both edges**, failing as early as possible:

- **Backend** — `forge_core.config.Settings`, a `pydantic-settings` model. Typed,
  defaulted, documented, cached via `get_settings()`. Invalid config raises at
  application startup.
- **Frontend** — `apps/web/env.mjs` using `@t3-oss/env-nextjs` + `zod`, imported
  by `next.config.mjs` so **an invalid environment fails the build**, with server
  and client variables explicitly separated.

Application code never reads raw `os.environ` or `process.env`.

## Rationale

- **Fail fast, fail loud.** A boot/build failure naming the offending variable
  beats a 500 error at 3am.
- **Config becomes self-documenting.** The `Settings` class and `env.mjs` schema
  _are_ the list of what Forge needs; `.env.example` follows from them.
- **Types at the boundary.** `settings.debug` is a real `bool`, not the string
  `"false"` — which is truthy and has caused this bug in every codebase ever.
- **Server/client separation is enforced.** `@t3-oss/env-nextjs` makes leaking a
  server secret into the browser bundle a build error rather than a security
  incident.
- Serves [E3 — explicit over implicit](../CORE_PRINCIPLES.md#e3--explicit-over-implicit).

## Alternatives considered

| Option                                  | Why not                                                                              |
| --------------------------------------- | ------------------------------------------------------------------------------------ |
| Raw `os.environ` / `process.env`        | Late, obscure failures; no types; no documentation                                   |
| A hand-rolled config module             | Reimplements validation, coercion, and error reporting badly                         |
| Runtime-only validation (no build gate) | Catches the frontend problem too late — after deploy                                 |
| A secrets manager only                  | Solves _delivery_ of config, not _validation_ of it. Complementary, not a substitute |

## Consequences

**Positive**

- Misconfiguration is caught at boot or build, with a precise message.
- One authoritative list of required configuration per app.
- No server secret can reach the client bundle.

**Negative / costs accepted**

- Adding a variable means editing the schema _and_ `.env.example` — deliberate
  friction, but friction.
- `get_settings()` is cached, so tests that manipulate the environment must
  construct `Settings()` directly or clear the cache.
- The frontend build now depends on a valid environment, which can surprise CI
  until defaults are set sensibly.

**Follow-ups**

- Keep `.env.example` files synchronised with the schemas.
- Secrets come from a manager in production; the schema still validates them.

## Revisit when

Configuration grows complex enough to need layering (per-environment files,
feature flags, dynamic reload), which would justify a dedicated config service.
