# Product Specification

> **Status:** Living document · **Audience:** product + engineering · **See also:** [VISION](./VISION.md) · [DOMAINS](./DOMAINS.md) · [USER_FLOWS](./USER_FLOWS.md) · [ROADMAP](./ROADMAP.md)

This is the index of _what Forge does_. Each capability links to its detailed
subsystem document — this file never duplicates them.

## Product summary

Forge is a single-user (multi-tenant-ready) Personal Operating System. A user
declares an **Identity**, and Forge runs a continuous loop that turns that
identity into **Quests**, rewards progress with **XP** and **Virtue/Skill**
growth, remembers everything in a **Memory** system, and reflects an honest
**Growth** trajectory back — with an AI coach and ML personalisation throughout.

## The core loop

```mermaid
flowchart LR
    A["Define / refine Identity"] --> B["AI proposes Quests"]
    B --> C["User commits & acts"]
    C --> D["Log outcomes"]
    D --> E["Award XP · move Virtues/Skills"]
    E --> F["Record to Memory"]
    F --> G["Reflect: Growth & next steps"]
    G --> B
```

Detailed step-by-step journeys are in [USER_FLOWS](./USER_FLOWS.md).

## Capabilities (MVP → mature)

| #   | Capability                  | What it does                                                       | Detail doc                                                       | Phase  |
| --- | --------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------------------- | ------ |
| 1   | **Identity**                | Capture & evolve the user's aspirational self and core values      | [DOMAINS §Identity](./DOMAINS.md#identity)                       | MVP    |
| 2   | **Character & Progression** | The user's avatar: level, standing, current virtues/skills         | [XP_SYSTEM](./XP_SYSTEM.md)                                      | MVP    |
| 3   | **Quests**                  | Bounded, time-aware commitments; AI-assisted generation; lifecycle | [QUEST_SYSTEM](./QUEST_SYSTEM.md)                                | MVP    |
| 4   | **Virtues & Sins**          | Track cultivation of virtues and friction patterns                 | [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md)                              | MVP    |
| 5   | **XP & Levels**             | Virtue-weighted experience economy and level curve                 | [XP_SYSTEM](./XP_SYSTEM.md)                                      | MVP    |
| 6   | **Skills**                  | Competences with mastery, decay, and prerequisite trees            | [SKILL_SYSTEM](./SKILL_SYSTEM.md)                                | v1     |
| 7   | **AI Coach**                | Conversational coaching grounded in the user's memory              | [AI_ARCHITECTURE](./AI_ARCHITECTURE.md)                          | MVP→v1 |
| 8   | **Memory**                  | Durable episodic + semantic memory with semantic retrieval         | [MEMORY_SYSTEM](./MEMORY_SYSTEM.md)                              | v1     |
| 9   | **Reflection / Growth**     | Honest trajectory reports across chosen dimensions                 | [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md), [XP_SYSTEM](./XP_SYSTEM.md) | v1     |
| 10  | **ML personalisation**      | Difficulty tuning, recommendations, burnout detection              | [ML_ARCHITECTURE](./ML_ARCHITECTURE.md)                          | v2     |

Phasing is defined precisely in [ROADMAP](./ROADMAP.md) and [MILESTONES](./MILESTONES.md).

## Primary surfaces

- **Daily dashboard** — today's quests, current standing, one-tap logging.
- **Coach** — a conversation with the AI, grounded in memory.
- **Reflection** — weekly/periodic growth review.
- **Identity & goals** — edit who you're becoming.
- **Library** — skills, quest history, achievements.

(UI specifics are intentionally out of scope here; interaction design lives with
the frontend work and [.claude/ux.md](../.claude/ux.md).)

## Explicit non-goals

- ❌ **Social feed / comparison.** Forge is about _your_ trajectory, not
  competition. (May revisit private accountability later — as an ADR.)
- ❌ **Generic to-do/project management.** Quests are identity-linked, not a
  task inbox.
- ❌ **Clinical/medical claims.** Not a therapist, doctor, or diagnostic tool.
- ❌ **Ad-driven or attention-maximising design.** See [CORE_PRINCIPLES P3](./CORE_PRINCIPLES.md#p3--anti-gamification-integrity).
- ❌ **Multiplayer / teams** in the near term (single-user first).

## Open product questions

These are unresolved and should become ADRs when decided:

1. **Virtue taxonomy** — is the fixed 6-virtue set right, or should it be
   partially user-configurable? (See [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md).)
2. **XP curve shape** — the concrete level formula and its balancing
   (see [XP_SYSTEM](./XP_SYSTEM.md#the-curve)).
3. **Memory retention & forgetting** — what, if anything, decays or is
   consolidated over time (see [MEMORY_SYSTEM](./MEMORY_SYSTEM.md#consolidation--forgetting)).
4. **Monetisation model** for the SaaS phase (see [ROADMAP](./ROADMAP.md)).
