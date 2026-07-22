# Milestones

> **Status:** Living document · **Audience:** everyone · **See also:** [ROADMAP](./ROADMAP.md) · [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md)

Concrete, checkable deliverables. [ROADMAP](./ROADMAP.md) explains _why_ this
order; this file defines _done_. No dates — this is a long-horizon personal
product, and fake deadlines produce fake progress. Milestones are sequenced, and
each has explicit **acceptance criteria**.

**Legend:** ✅ done · 🔨 in progress · ⬜ not started

---

## M0 — Engineering foundation ✅

- [x] Monorepo: pnpm + Turborepo (JS), uv workspace (Python), unified `Makefile`
- [x] `forge-domain` — pure DDD core, zero third-party deps, purity guard test
- [x] `forge-core` / `forge-ai` / `forge-ml` packages with ports
- [x] `apps/api` (FastAPI, `/health`), `apps/web` (Next.js shell)
- [x] Docker Compose (pgvector + Redis), multi-stage non-root images
- [x] Lint/format/type-check/test across both languages; Husky + commitlint; CI
- [x] Product & architecture knowledge base + ADRs

**Acceptance:** `make install && make lint && make type-check && make test` all
pass from a clean clone; the domain purity test enforces the Dependency Rule.

---

## M1 — Domain rules implemented ⬜

Turn the documented skeletons into real, tested rules.

- [ ] `Identity` invariants; `Character.redefine_identity` + event
- [ ] `Quest` lifecycle guards (all illegal transitions rejected)
- [ ] `XP` arithmetic + non-negativity; `Progression` curve (`B`, `E` fixed)
- [ ] Virtue standing movement, decay, diminishing returns
- [ ] Reward computation on `QuestCompleted`

**Acceptance:** every invariant in [DOMAINS](./DOMAINS.md) has a passing test;
no `NotImplementedError` remains in `forge-domain`; mutation-style edge cases
(double completion, illegal transition, negative XP) are covered.

---

## M2 — Persistence & events ⬜

- [ ] First Alembic migration for the [logical model](./DATABASE.md)
- [ ] Repository adapters implemented (Character, Quest, Skill)
- [ ] Append-only `xp_ledger` with idempotency on `source_event_id`
- [ ] In-process event dispatcher; handlers idempotent

**Acceptance:** an aggregate round-trips through Postgres without the domain
importing SQLAlchemy; replaying the same event twice awards XP once.

---

## M3 — API & web loop ⬜

- [ ] Endpoints: identity, character/standing, quest CRUD + complete
- [ ] Onboarding flow (identity conversation → first quest)
- [ ] Daily dashboard with one-tap completion
- [ ] Reward explanation UI ("why did I get this XP?")

**Acceptance:** [User flow 1 and 2](./USER_FLOWS.md) are completable end-to-end in
a browser, with no manual DB edits.

---

## M4 — AI quest generation ⬜

- [ ] `LLMProvider` adapter (one provider) + role-based routing config
- [ ] Quest generator with schema-validated structured output
- [ ] Generated quests land in `DRAFT`; rejection captured as signal
- [ ] Golden-set evaluation tests; no live API calls in CI

**Acceptance:** proposals are specific, bounded, virtue-tagged, and laddered to
identity; malformed model output is rejected and retried, never persisted.

> **M1–M4 together = MVP** ([ROADMAP Phase 1](./ROADMAP.md#phase-1--mvp-the-loop-closes)).
> **Gate:** the author uses Forge daily for 4 consecutive weeks.

---

## M5 — Memory system ⬜

- [ ] `memory_items` + `memory_embeddings` (pgvector, HNSW)
- [ ] Embedding adapter (local model preferred) + async generation
- [ ] Hybrid retrieval (similarity · recency · salience · type)
- [ ] Memory written from domain events
- [ ] Per-item private flag honoured in all AI context

**Acceptance:** the coach cites a real past event unprompted; retrieval latency
is acceptable; a private item never appears in a provider request.

---

## M6 — Reflection & Growth ⬜

- [ ] Period assembly (events, virtue deltas, XP composition)
- [ ] AI synthesis with honest tone (reports stagnation)
- [ ] Pattern confirmation → semantic memory promotion
- [ ] Identity redefinition from within reflection

**Acceptance:** [User flow 4](./USER_FLOWS.md#4-reflection-ritual-weekly) works
end-to-end; a stagnating dimension is surfaced rather than hidden.

---

## M7 — Skills ⬜

- [ ] Skill aggregate, per-character mastery, logarithmic gain, decay with floor
- [ ] Prerequisite DAG (advisory warnings, not locks)
- [ ] Quest ↔ skill attachment and mastery rewards

**Acceptance:** mastery responds to practice and decays realistically; a
prerequisite gap produces a proposed foundational quest.

---

## M8 — Reliability ⬜

- [ ] Transactional outbox (`domain_events.dispatched_at`)
- [ ] Background worker (expiry, embeddings, consolidation)
- [ ] Structured logs + basic metrics/tracing
- [ ] Backup & restore rehearsed

**Acceptance:** killing the API mid-transaction loses no events; a restore drill
succeeds from backup alone.

---

## M9 — ML personalisation ⬜

- [ ] Feature extraction from the event log
- [ ] Difficulty calibrator + completion-likelihood model (XGBoost)
- [ ] Model registry with versioned artifacts + metrics
- [ ] Burnout detection + course-correction flow
- [ ] Graceful degradation to heuristics on inference failure

**Acceptance:** personalised difficulty beats the heuristic on calibration; the
burnout flow triggers on replayed historical over-commitment.

---

## M10 — Multi-user & SaaS ⬜

- [ ] Auth (sign-up, sign-in, sessions)
- [ ] Tenant isolation enforced and tested adversarially
- [ ] Cold-start onboarding with population priors
- [ ] Billing, quotas, per-user AI cost caps
- [ ] Privacy policy, data export/deletion tooling, SLOs

**Acceptance:** two accounts cannot observe each other's data under adversarial
tests; a new user reaches their first completed quest without author intervention.

---

## Cross-cutting, always-on

These are not milestones; they are standing obligations.

- Every significant decision gets an [ADR](./adr/).
- Docs updated in the same PR as the behaviour they describe.
- `main` stays green; the Dependency Rule is never bypassed.
