# Roadmap

> **Status:** Living document · **Audience:** everyone · **See also:** [MILESTONES](./MILESTONES.md) · [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) · [VISION](./VISION.md)

Themes and sequencing. Concrete, checkable deliverables live in
[MILESTONES](./MILESTONES.md); this document explains **why the order is what it
is**.

## Sequencing principle

Build **loop-first, depth-second**. A shallow loop that closes end-to-end teaches
us more than any subsystem built in isolation, because Forge's value is in the
_loop_, not any single mechanic. Every phase must leave the product usable by a
real person — starting with its author.

## Phase 0 — Foundation ✅ _complete_

Monorepo, tooling, CI, Docker, the pure DDD domain skeleton, and this knowledge
base.

**Why first:** the domain model and the Dependency Rule are the decisions that are
expensive to reverse later ([adr/0006](./adr/0006-ddd-and-dependency-rule.md)).
Everything else is comparatively cheap to change.

## Phase 1 — MVP: the loop closes

_Goal: one user (the author) can run the identity → quest → XP → reflect loop
daily, for weeks, and get value._

- Domain rules implemented: Identity, Character, Quest lifecycle, XP award,
  virtue movement.
- Persistence: first migrations, repository adapters, event dispatch.
- API: quest CRUD + completion, character/standing, identity.
- Web: onboarding, daily dashboard, one-tap completion.
- AI: quest generation + basic coaching (no memory yet).

**Deliberately deferred:** memory, skills, ML, auth. The loop must work before it
gets clever.

**Done when:** the author uses it daily for four consecutive weeks without
touching the database by hand.

## Phase 2 — v1: memory & depth

_Goal: Forge stops being a tracker and starts being a coach._

- **Memory system** — episodic + semantic, pgvector retrieval, hybrid scoring.
- **Reflection ritual** — weekly synthesis, pattern confirmation, Growth reporting.
- **Skills** — mastery, decay, prerequisite trees.
- **Coach grounded in memory** — the "you tried this in March" moment.
- Transactional outbox + background worker.

**Why now:** memory only pays off once there is history to remember. Building it
in Phase 1 would have meant retrieving from an empty store.

**Done when:** the coach reliably references real past events and the user reports
that reflection changes their behaviour.

## Phase 3 — v2: intelligence

_Goal: the system adapts to this particular person._

- Difficulty calibration and completion-likelihood models.
- **Burnout / anomaly detection** and course-correction flow.
- Quest recommendation ranking.
- Model registry, offline training, evaluation harness.

**Why after memory:** ML needs a behavioural history to learn from. Trained on
Phase-1 data alone it would mostly encode noise.

**Done when:** personalised difficulty measurably beats the heuristic on
completion-rate calibration.

## Phase 4 — v3: multi-user & SaaS

_Goal: Forge serves people other than its author._

- Authentication, authorisation, tenant isolation enforcement.
- Onboarding for cold-start users (population priors).
- Billing, plans, quotas; per-user AI cost controls.
- Operational maturity: observability, backups, incident process, SLOs.
- Compliance: privacy policy, DSR tooling, data residency.

**Why last:** multi-tenancy is a _readiness_ concern the architecture already
respects ([E6](./CORE_PRINCIPLES.md#e6--build-for-tenant-1-of-many)) — every table
is user-scoped from day one — but the _product_ must be proven before the
operational burden of serving strangers is worth carrying.

## Phase 5 — beyond

Candidates, each requiring an ADR before adoption:

- Local-first / offline-capable client.
- BYOK and fully local model operation.
- Private accountability partners (carefully — see
  [non-goals](./PRODUCT_SPECIFICATION.md#explicit-non-goals)).
- Integrations (calendar, health data) as _evidence_ sources for quests.
- Mobile client.

## What would change this roadmap

Honest triggers for re-planning:

- **The loop doesn't hold.** If the author stops using Phase 1 daily, no amount
  of memory or ML will save it — return to the loop.
- **Memory underwhelms.** If grounded coaching doesn't feel materially better
  than ungrounded, the thesis in [VISION](./VISION.md#the-thesis) is wrong and
  needs revisiting.
- **AI economics shift.** Cheaper frontier models could pull Phase 3 work earlier;
  expensive ones push toward local models.
