# Domains & Ubiquitous Language

> **Status:** Living document · **Audience:** engineering + product · **See also:** [EVENTS](./EVENTS.md) · [DATABASE](./DATABASE.md) · [SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md) · [adr/0006](./adr/0006-ddd-and-dependency-rule.md)

This is the map of Forge's problem space, expressed in Domain-Driven Design
terms. The **bounded contexts** here correspond directly to the modules in
[`packages/forge-domain`](../packages/forge-domain). If code and this document
disagree, that is a bug in one of them.

## Context map

```mermaid
flowchart TB
    subgraph Core["Core domain (the reason Forge exists)"]
        CH["Character"]
        VI["Virtues & Sins"]
        PR["Progression (XP · Level · Growth)"]
        QU["Quests"]
    end
    subgraph Supporting["Supporting domains"]
        ID["Identity"]
        SK["Skills"]
        ME["Memory"]
    end
    subgraph Generic["Generic / outer (not in forge-domain)"]
        AI["AI providers"]
        ML["ML models"]
        AUTH["Identity/Access (future)"]
    end

    ID --> CH
    CH --> PR
    QU --> PR
    QU --> VI
    QU --> SK
    VI --> PR
    ME -.grounds.- AI
    AI -.proposes.- QU
    ML -.tunes.- QU
```

- **Core domain** — the differentiated heart: the Character and the virtue-based
  progression that quests drive. This is where our hardest thinking goes.
- **Supporting domains** — necessary and specific to Forge, but not the
  differentiator (Identity, Skills, Memory).
- **Generic / outer** — capabilities we integrate but do not _own_ as business
  rules (AI, ML, and eventually auth). These live **outside** `forge-domain` as
  adapters (see [AI_ARCHITECTURE](./AI_ARCHITECTURE.md), [ML_ARCHITECTURE](./ML_ARCHITECTURE.md)).

## Bounded contexts

Each context below lists its **aggregate(s)**, key **value objects**, and its
**invariants** (the rules the aggregate guards). The concrete rule bodies are
deferred — this document is the specification the domain code implements.

### Identity

- **Kind:** value object (owned by Character).
- **Meaning:** the user's aspirational self — a `statement` plus a set of
  `core_values`. The root everything ladders up to ([CORE_PRINCIPLES P1](./CORE_PRINCIPLES.md#p1--identity-is-the-root)).
- **Invariants:** non-empty statement; non-empty, de-duplicated core values.
- **Evolves via:** a deliberate _reflection ritual_, never silent edits.

### Character

- **Kind:** aggregate root (the central aggregate).
- **Meaning:** the digital embodiment of the user — owns their Identity and their
  progression standing; references Skills and Quests by id (they are their own
  aggregates, kept outside Character's boundary for small, cheap transactions).
- **Invariants:** exactly one Identity at a time; XP is only ever added via
  domain operations that also emit the right events.

### Virtues & Sins

- **Kind:** value objects (`Virtue`, `Sin`) + a fixed taxonomy (`VirtueKind`,
  `SinKind`).
- **Meaning:** `Virtue` = a bounded standing (0–100) in one of six cultivated
  virtues; `Sin` = a recorded friction pattern that counteracts cultivation.
- **Invariants:** scores within bounds; decay toward baseline is applied by the
  Progression service, not ad hoc. Full model + the _sin-framing tension_ in
  [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md).

### Quests

- **Kind:** aggregate root.
- **Meaning:** a bounded, time-aware commitment — the primary action loop. Types,
  generation, and rewards in [QUEST_SYSTEM](./QUEST_SYSTEM.md).
- **Invariants:** the lifecycle `DRAFT → ACTIVE → {COMPLETED | ABANDONED |
EXPIRED}` — no illegal transitions; a completed quest is immutable.

### Skills

- **Kind:** aggregate root.
- **Meaning:** a competence developed through practice; forms prerequisite trees;
  mastery decays without use. Details in [SKILL_SYSTEM](./SKILL_SYSTEM.md).
- **Invariants:** mastery within bounds; prerequisites respected.

### Progression (XP · Level · Growth)

- **Kind:** value objects (`XP`, `Level`, `Growth`) + domain service
  (`Progression`).
- **Meaning:** `XP` = non-negative experience; `Level` = derived from total XP by
  the `Progression` service's curve; `Growth` = a _trajectory_ snapshot (the
  honest reflection output, not a raw score).
- **Invariants:** XP non-negative; the XP→Level curve is pure and deterministic.
  Model in [XP_SYSTEM](./XP_SYSTEM.md).

### Memory

- **Kind:** supporting domain (spans domain concepts + an outer vector store).
- **Meaning:** durable episodic and semantic memory that gives the AI continuity.
  Because retrieval depends on embeddings + pgvector (infrastructure), Memory is
  specified here but its heavy machinery lives outward. See
  [MEMORY_SYSTEM](./MEMORY_SYSTEM.md).

## Ubiquitous language (glossary)

Use these exact words in code, docs, and UI. Drift here causes bugs.

| Term                  | Definition                                                                   |
| --------------------- | ---------------------------------------------------------------------------- |
| **Identity**          | The user's declared aspirational self (statement + core values).             |
| **Character**         | The user's in-system embodiment; the central aggregate.                      |
| **Virtue**            | A cultivated positive trait; a bounded standing 0–100.                       |
| **Sin**               | A recorded friction pattern that counteracts virtue (never a moral verdict). |
| **Skill**             | A competence developed through practice; has mastery and prerequisites.      |
| **Quest**             | A bounded, time-aware commitment that yields rewards on completion.          |
| **XP**                | Experience points — the currency of progression; virtue-weighted.            |
| **Level**             | A milestone derived from total XP via the progression curve.                 |
| **Progression**       | The domain service mapping XP → Level and computing thresholds.              |
| **Growth**            | A trajectory snapshot over a period — the reflection output.                 |
| **Memory**            | Durable episodic/semantic record enabling AI continuity.                     |
| **Reflection**        | A deliberate review ritual (may update Identity/Growth).                     |
| **Domain event**      | A past-tense fact emitted by an aggregate (see [EVENTS](./EVENTS.md)).       |
| **Repository (port)** | The domain's interface for persisting an aggregate.                          |
| **Adapter**           | An outer-layer implementation of a port (e.g. SQLAlchemy repo).              |

## Why these boundaries

Aggregates are drawn so that **one transaction changes one aggregate**. Quests,
Skills, and Character are separate roots because they change on different cadences
and for different reasons; forcing them into one aggregate would create wide,
contended transactions and couple unrelated rules. Cross-aggregate consistency is
achieved **eventually**, via [domain events](./EVENTS.md) (e.g. `QuestCompleted`
→ award XP on the Character), not via giant transactions. This is a deliberate
trade-off favouring scalability and clarity over immediate consistency.
