# Vision

> **Status:** Living document · **Audience:** everyone · **See also:** [CORE_PRINCIPLES](./CORE_PRINCIPLES.md) · [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) · [ROADMAP](./ROADMAP.md)

## The one sentence

**Forge is an operating system for the self** — a private, AI-native system that
turns who you _want to become_ into a concrete, daily, measurable practice, and
shows you honestly whether you are becoming that person.

## The problem

People do not lack goals; they lack a **system** that connects goals to daily
action and connects daily action back to identity. The tools we use today are
fragmented and shallow:

- **Habit trackers** count streaks but are blind to _why_ a habit matters or
  whether it is still the right habit.
- **Note apps / journals** capture reflection but never act on it.
- **Productivity apps** optimise task throughput, not personal growth — finishing
  more tasks is not the same as becoming wiser, healthier, or more disciplined.
- **AI chatbots** give great advice in the moment but have **no memory, no
  continuity, and no stake** in your long-term trajectory.

The result: effort without direction, or direction without follow-through. The
feedback loop between _identity → action → growth_ is broken.

## The thesis

Three forces make a genuinely new kind of tool possible now:

1. **Identity-based change works.** Durable behaviour change comes from changing
   who you believe you are, not from chasing outcomes. Forge makes **identity the
   root object** everything else is derived from.
2. **LLMs can hold context and coach.** A system can now understand a person's
   situation in natural language, propose next steps, and reflect back patterns —
   _if_ it is given durable memory and clear structure to operate within.
3. **A progression system creates a compounding loop.** Borrowing the mechanics
   that make games compelling — clear goals (Quests), visible growth (XP/Levels),
   and a sense of who you are becoming (Virtues/Skills) — makes the boring middle
   of self-improvement sustainable.

Forge is the synthesis: **structure (a virtue-based progression domain) +
intelligence (AI/ML) + continuity (a memory system)**.

## What Forge is

A Personal Operating System with four cooperating layers:

```mermaid
flowchart TD
    I["🎯 Identity<br/>who you are becoming"] --> Q["⚔️ Quests<br/>bounded daily action"]
    Q --> P["📈 Progression<br/>XP · Levels · Virtues · Skills"]
    P --> R["🪞 Reflection<br/>honest trajectory (Growth)"]
    R --> I
    AI(["🤖 AI coach & generator"]) -.proposes/reflects.- Q
    AI -.reads/writes.- M[("🧠 Memory")]
    ML(["📊 ML models"]) -.personalise/predict.- Q
    M -.continuity.- R
```

- **Identity** — the aspirational anchor (who you're becoming, your core values).
- **The action loop** — AI-assisted **Quests** translate identity into bounded,
  time-aware commitments; completing them awards **XP** and moves **Virtues** and
  **Skills**.
- **Reflection** — the system reports **Growth**: not a vanity score, but an
  honest trajectory across the dimensions you said you cared about.
- **Continuity** — a **Memory system** gives the AI real, durable context so the
  coaching compounds instead of resetting every session.

## What Forge is not (guardrails on the vision)

- **Not another dopamine slot machine.** Progression must track _real_ growth. We
  actively design against vanity metrics and manipulative engagement
  (see [CORE_PRINCIPLES](./CORE_PRINCIPLES.md) → _Anti-gamification integrity_).
- **Not a surveillance product.** The user owns their data; the default is
  privacy. Forge works _for_ the user, never on behalf of an advertiser.
- **Not a replacement for professional care.** It is a growth companion, not a
  therapist or doctor. Boundaries are explicit (see
  [AI_ARCHITECTURE](./AI_ARCHITECTURE.md) → _Safety_).

## North star & how we'll know it's working

**North star:** _sustained, self-reported and behaviourally-evidenced progress
toward the user's stated identity._

We deliberately avoid time-in-app as a success metric — that would reward
addiction, not growth. Leading indicators we _do_ care about:

- **Identity clarity** — the user can articulate who they're becoming and it is
  reflected in their quests.
- **Loop completion** — a healthy, _sustainable_ cadence of quests completed
  (not maximised — see anti-burnout).
- **Trajectory** — virtue/skill trends moving in the intended direction over
  weeks and months.
- **Trust** — the user relies on Forge's memory and coaching enough to be honest
  with it.

## Audience & the single-user → SaaS arc

Forge is being built **single-user first**: one person, deeply served, is the
fastest path to a product that is actually good. Every architectural decision,
however, treats that single user as **tenant #1 of many** — the domain is
user-scoped, the data model is multi-tenant-ready, and nothing assumes a shared
global state (see [SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md)). The
[ROADMAP](./ROADMAP.md) makes the transition explicit.

## Time horizon

This is a five-year-plus product. The engineering foundation
([SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md)) prizes a pure, framework-free
domain precisely so the _product_ — the virtue and progression model that is the
heart of Forge — can evolve for years without being held hostage by a database or
an AI vendor.
