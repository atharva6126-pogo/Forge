# Core Principles

> **Status:** Living document · **Audience:** everyone · **See also:** [VISION](./VISION.md) · [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) · [adr/](./adr/)

These are the non-negotiable commitments that every product and engineering
decision is measured against. When a decision is hard, return here. When two
principles conflict, the **product principles** (P) generally win over the
**engineering principles** (E) — but the conflict should be recorded as an
[ADR](./adr/).

---

## Product principles

### P1 — Identity is the root

Everything derives from who the user is trying to become. A quest that does not
ladder up to the user's [Identity](./DOMAINS.md#identity) is noise. Features are
judged by whether they strengthen the _identity → action → growth → identity_
loop, not by whether they are individually clever.

### P2 — Honest measurement

Forge's credibility rests on telling the truth. XP, levels, and virtue scores
must reflect **real** progress. We never inflate numbers to make the user feel
good, and we surface stagnation or regression plainly (kindly, but plainly). A
metric we cannot defend as honest, we do not show. See
[XP_SYSTEM](./XP_SYSTEM.md#anti-inflation) and [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md).

### P3 — Anti-gamification integrity

Game mechanics are a means (sustaining motivation through the boring middle), not
an end. We design **against** the failure mode of most gamified apps: extrinsic
rewards crowding out intrinsic motivation (the _overjustification effect_).
Concretely:

- No manipulative engagement loops, no artificial scarcity, no streak-anxiety
  designed to punish rest.
- Rewards are tied to growth-relevant action, never to app-opening or time spent.
- The user can always see _why_ they earned something.

### P4 — Sustainable pace over maximisation

More quests completed is **not** the goal. Burnout is an explicit failure state
the system watches for and actively discourages (see
[ML_ARCHITECTURE](./ML_ARCHITECTURE.md#burnout--anomaly-detection) and
[QUEST_SYSTEM](./QUEST_SYSTEM.md#difficulty--load)). Rest is legitimate and can be
virtuous (Temperance).

### P5 — Compassion, not judgment

Forge models "sins" (counter-virtues) but treats them as **friction patterns to
understand, never moral failings to punish**. There is no shame mechanic. This is
a deliberate reframing of the classical vice language — see the design tension
noted in [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md#the-sin-framing-a-deliberate-tension).

### P6 — User data sovereignty & privacy by default

The user owns their data, including their memory and reflections. Private by
default; export and deletion are first-class, not afterthoughts. This is both an
ethical stance and, later, a product differentiator. See [.claude/security.md](../.claude/security.md).

### P7 — The user is the agent, the AI is the assistant

Forge proposes; the user disposes. The AI never silently changes the user's
identity, completes quests on their behalf, or makes irreversible decisions
without consent. Agency stays with the human.

---

## Engineering principles

### E1 — The Dependency Rule

Dependencies point **inward** toward the pure domain. Business rules live in
`forge-domain` and never import a framework, a database, or an AI provider. This
is what lets the product outlive any given technology choice. See
[SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md) and
[adr/0006](./adr/0006-ddd-and-dependency-rule.md).

### E2 — Domain and persistence are separate

The shape of a business concept is decided by the domain, not by what is
convenient for the database or an ORM. Persistence models are an outer detail.
See [adr/0008](./adr/0008-domain-vs-persistence-separation.md).

### E3 — Explicit over implicit

Configuration is validated at both edges ([adr/0009](./adr/0009-config-validation-both-edges.md)),
dependencies are declared not hoisted, and wiring happens at a visible
composition root. Magic is a maintenance cost we refuse to pay.

### E4 — Decisions are recorded

Significant choices become [ADRs](./adr/). Six months from now, _why_ must be as
recoverable as _what_. If you find yourself changing a design, write the ADR
first.

### E5 — Test the rules, type the edges

The domain's rules get unit tests; the boundaries (config, API, providers) get
strong types and contract tests. Coverage follows risk, not vanity. See
[.claude/testing.md](../.claude/testing.md).

### E6 — Build for tenant #1 of many

Single-user now, multi-tenant-ready always. Nothing assumes a global singleton
user. See [VISION](./VISION.md#audience--the-single-user--saas-arc).

---

## How principles are enforced

| Principle                         | Enforced by                                                                               |
| --------------------------------- | ----------------------------------------------------------------------------------------- |
| E1 (Dependency Rule)              | `forge-domain` purity test + Ruff banned-imports + code review                            |
| E2 (domain/persistence)           | Repository ports in domain, adapters in `forge-core`                                      |
| E3 (explicit config)              | `pydantic-settings` + `@t3-oss/env-nextjs` fail-fast                                      |
| E4 (decisions recorded)           | PR template checklist + `docs/adr/`                                                       |
| P2/P3 (honest, anti-gamification) | Design review against these principles; metric definitions in [XP_SYSTEM](./XP_SYSTEM.md) |
