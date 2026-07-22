# Testing strategy

Vitest (unit/component) · Playwright (e2e) · pytest (Python).

## Philosophy

**Test the rules; type the edges.** The domain earns thorough unit tests because
it holds the product's value. Boundaries (config, HTTP, providers) get strong types
and contract tests. Coverage follows risk, not a percentage target — a repo at 90%
coverage with untested invariants is worse than one at 60% with them covered.

Test **behaviour**, not implementation. A test that breaks on every refactor is a
liability.

## The shape

```
        ╱ e2e ╲          few — critical journeys from docs/USER_FLOWS.md
      ╱ integration ╲    some — API + real DB, repository round-trips
    ╱   unit / domain  ╲ many — fast, no I/O, all the rules
```

## Domain tests (the important ones)

- **No I/O ever.** No DB, no network, no fixtures. Milliseconds.
- Cover every invariant in [`docs/DOMAINS.md`](../docs/DOMAINS.md): illegal state
  transitions rejected, bounds enforced, events recorded.
- Assert the **negative** cases — that completing a completed quest raises, that
  XP can't go negative. Rules are defined by what they forbid.
- The **purity test** (`test_purity.py`) enforces the Dependency Rule. If it
  fails, fix the import, never the test.

```bash
uv run pytest packages/forge-domain
```

## Backend tests

- `TestClient` for API tests (`client` fixture in `apps/api/tests/conftest.py`).
- Repository adapters get **round-trip tests**: aggregate → row → aggregate is
  lossless.
- **Idempotency tests** for event handlers — dispatch the same `event_id` twice,
  assert one XP award.
- `asyncio_mode = "auto"`; just write `async def test_…`.
- Never hit a real LLM/embedding provider — fake the port.

## Frontend tests

- **Vitest + Testing Library.** Query through the accessible tree (`getByRole`,
  `getByLabelText`), never by class name or test-id-by-default.
- Test what the user experiences: rendered output and interaction results.
- Mock at the network boundary, not the component boundary.

```bash
pnpm --filter @forge/web test
```

## E2E

- Playwright, covering the journeys in
  [`docs/USER_FLOWS.md`](../docs/USER_FLOWS.md) — onboarding and the daily loop
  first.
- Kept separate from `test` so unit runs never require browsers
  (`pnpm exec playwright install` first).
- Few and high-value: e2e is slow and flaky by nature; use it for journeys, not
  for edge cases a unit test can cover.

## AI/ML tests

- **No live API calls in CI, ever.**
- Golden-set tests assert _properties_ of output (bounded, virtue-tagged,
  non-duplicative), never exact strings — models are non-deterministic.
- Contract tests for structured output, including malformed responses.
- ML: assert graceful degradation to heuristics when inference fails.

## Conventions

|         |                                       |
| ------- | ------------------------------------- |
| Python  | `test_*.py`, `test_<behaviour>` names |
| TS unit | `*.test.ts(x)` beside the source      |
| E2E     | `apps/web/e2e/*.spec.ts`              |

Name tests for the behaviour: `test_completing_a_completed_quest_is_rejected`,
not `test_quest_2`.

## Running everything

```bash
make test          # vitest + pytest
uv run pytest      # Python only
pnpm run test      # JS only
```

Both CI jobs must pass. **Report failures honestly** — never describe a suite as
passing without running it.
