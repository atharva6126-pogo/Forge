# Quest System

> **Status:** Living document · **Audience:** product + engineering · **See also:** [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md) · [XP_SYSTEM](./XP_SYSTEM.md) · [SKILL_SYSTEM](./SKILL_SYSTEM.md) · [AI_ARCHITECTURE](./AI_ARCHITECTURE.md)

Quests are where identity becomes action. Everything else in Forge either feeds
quest generation or consumes quest outcomes.

## What a quest is (and isn't)

A **Quest** is a _bounded, time-aware commitment tied to an identity_. Three
properties are load-bearing:

- **Bounded** — it has a definition of done. "Get fit" is not a quest; "run 5km
  three times this week" is.
- **Time-aware** — it has a window. Without one, quests silently become a
  guilt-inducing backlog.
- **Identity-linked** — it ladders up to who the user is becoming, and carries
  the virtue tags that make its completion _mean_ something.

A quest is **not** a to-do item. Forge is deliberately not a task manager
([non-goals](./PRODUCT_SPECIFICATION.md#explicit-non-goals)). If a thing does not
build character or skill, it does not belong here.

## Types

| Type            | Horizon                  | Example                               | Primary yield             |
| --------------- | ------------------------ | ------------------------------------- | ------------------------- |
| **Daily**       | 1 day, recurring         | Morning pages                         | Discipline; streak signal |
| **Challenge**   | Days–weeks, one-off      | Have the hard conversation            | Courage; high XP          |
| **Project**     | Weeks–months, milestoned | Ship the side project                 | Multiple virtues + Skill  |
| **Learning**    | Ongoing, spaced          | Spanish, 20 min/day                   | Wisdom + Skill mastery    |
| **Restorative** | As needed                | Full rest day; no screens after 21:00 | **Temperance**            |

**Restorative quests exist deliberately.** A progression system that only rewards
exertion teaches users to grind until they break. Making rest a _first-class,
XP-earning quest_ is how [P4 — sustainable pace](./CORE_PRINCIPLES.md#p4--sustainable-pace-over-maximisation)
becomes a mechanic instead of a slogan.

## Lifecycle

```mermaid
stateDiagram-v2
    [*] --> DRAFT: created (user or AI)
    DRAFT --> ACTIVE: user commits
    DRAFT --> [*]: discarded
    ACTIVE --> COMPLETED: definition of done met
    ACTIVE --> ABANDONED: user withdraws
    ACTIVE --> EXPIRED: window elapsed
    COMPLETED --> [*]
    ABANDONED --> [*]
    EXPIRED --> [*]
```

The `Quest` aggregate guards these transitions — there is no path from
`COMPLETED` back to `ACTIVE`, and a completed quest is immutable. Each transition
records a [domain event](./EVENTS.md#catalogue).

**Why `ABANDONED` and `EXPIRED` are distinct:** abandonment is a _choice_
(signal: the quest was wrong, or avoidance is happening); expiry is _drift_
(signal: over-commitment or poor scoping). They mean different things to the
coach and to the ML difficulty model, so conflating them would lose information.
Neither is punished — both are data.

## Generation

Quests come from three places, in decreasing order of trust:

1. **User-authored** — always allowed; the user is the agent
   ([P7](./CORE_PRINCIPLES.md#p7--the-user-is-the-agent-the-ai-is-the-assistant)).
2. **AI-proposed** — grounded in Identity, recent [Memory](./MEMORY_SYSTEM.md),
   current virtue standings, and open skill goals.
3. **System-suggested** — recurring templates and streak continuations.

```mermaid
flowchart LR
    ID["Identity"] --> GEN
    MEM["Memory: recent context"] --> GEN
    VS["Virtue standings<br/>(where is the gap?)"] --> GEN
    SK["Skill goals"] --> GEN
    GEN["AI quest generator"] --> D["DRAFT quests"]
    D --> U{"User reviews"}
    U -->|accept| ACT["ACTIVE"]
    U -->|edit| ACT
    U -->|reject| X["Discarded (signal to ML)"]
```

**AI-generated quests always land in `DRAFT`.** The AI never commits the user to
anything. Rejections are valuable training signal, not failures.

Quality bar for a generated quest: specific, bounded, scoped to available time,
tied to a virtue the user cares about, and _not_ a repeat of something recently
rejected.

## Difficulty & load

Each quest carries a **difficulty** estimate driving both XP yield
([XP_SYSTEM](./XP_SYSTEM.md)) and load management.

- Initially heuristic (type + estimated effort + user-declared).
- Later ML-calibrated from this user's completion history
  ([ML_ARCHITECTURE](./ML_ARCHITECTURE.md)).

The target is **productive difficulty**: hard enough to matter, achievable enough
to sustain — the flow-channel idea, and the reason difficulty must be _personal_
rather than absolute.

**Load management** is an explicit guardrail. Forge tracks committed difficulty
across active quests and will:

- warn before the user takes on more than their historical completion capacity,
- propose restorative quests when load or abandonment rates spike,
- **never** shame a user for having fewer active quests.

Over-commitment is the most common failure mode in self-improvement tools; the
system treats it as a bug to prevent, not engagement to celebrate.

## Rewards

On `QuestCompleted` the quest yields:

- **XP**, scaled by difficulty and tagged by virtue → [XP_SYSTEM](./XP_SYSTEM.md)
- **Virtue movement** on tagged virtues → [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md)
- **Skill mastery** where a skill is attached → [SKILL_SYSTEM](./SKILL_SYSTEM.md)
- **A memory record** so the coach remembers what actually happened →
  [MEMORY_SYSTEM](./MEMORY_SYSTEM.md)

Rewards are computed from the quest's _declared_ tags at completion time. They are
never retroactively edited — that would break
[honest measurement](./CORE_PRINCIPLES.md#p2--honest-measurement).

## Open questions

1. Should partial completion yield partial rewards, or is binary done/not-done
   more honest?
2. Should quests support explicit dependencies (quest chains), or does the skill
   tree already cover that?
3. How aggressively should expiry auto-close quests — silently, or with a prompt?
