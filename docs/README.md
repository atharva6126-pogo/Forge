# Forge Documentation

**This directory is the single source of truth for Forge.** Every implementation
decision derives from these documents. Code implements what is specified here;
when the two disagree, that is a bug worth raising, not a choice to make quietly.

- **What Forge is and does** → the documents below
- **Why it is built this way** → [`adr/`](./adr/)
- **How to work in this repo** → [`../.claude/`](../.claude/)

---

## Documentation map

How every document relates to every other:

```mermaid
flowchart TB
    subgraph WHY["Why — intent"]
        V["VISION"]
        CP["CORE_PRINCIPLES"]
    end

    subgraph WHAT["What — the product"]
        PS["PRODUCT_SPECIFICATION"]
        UF["USER_FLOWS"]
        RM["ROADMAP"]
        MS["MILESTONES"]
    end

    subgraph MODEL["The model — domain"]
        DM["DOMAINS"]
        EV["EVENTS"]
    end

    subgraph SYS["Subsystems — mechanics"]
        QS["QUEST_SYSTEM"]
        VS["VIRTUE_SYSTEM"]
        XP["XP_SYSTEM"]
        SK["SKILL_SYSTEM"]
        MEM["MEMORY_SYSTEM"]
    end

    subgraph TECH["How — technical"]
        SA["SYSTEM_ARCHITECTURE"]
        DB["DATABASE"]
        AI["AI_ARCHITECTURE"]
        ML["ML_ARCHITECTURE"]
    end

    ADR["adr/ — decisions"]

    V --> CP
    CP --> PS
    V --> PS
    PS --> UF
    PS --> RM
    RM --> MS

    PS --> DM
    DM --> EV
    DM --> QS & VS & XP & SK & MEM

    QS <--> VS
    QS <--> XP
    QS <--> SK
    VS <--> XP
    MEM --> AI
    ML --> QS

    DM --> SA
    EV --> SA
    SA --> DB
    MEM --> DB
    SA --> AI & ML

    CP -.governs.-> ADR
    ADR -.justifies.-> SA & DB & AI & ML & DM
```

---

## Reading paths

**New engineer, day one**
[VISION](./VISION.md) → [CORE_PRINCIPLES](./CORE_PRINCIPLES.md) →
[PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) → [DOMAINS](./DOMAINS.md) →
[SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md) → [adr/](./adr/)

**Product thinking** → [VISION](./VISION.md) · [CORE_PRINCIPLES](./CORE_PRINCIPLES.md) · [USER_FLOWS](./USER_FLOWS.md) · the subsystem docs

**Implementing a feature** → [DOMAINS](./DOMAINS.md) → the subsystem doc → [EVENTS](./EVENTS.md) → [DATABASE](./DATABASE.md)

**Working on AI/ML** → [AI_ARCHITECTURE](./AI_ARCHITECTURE.md) · [ML_ARCHITECTURE](./ML_ARCHITECTURE.md) · [MEMORY_SYSTEM](./MEMORY_SYSTEM.md) · [adr/0004](./adr/0004-ai-ml-package-layout.md)

**Planning** → [ROADMAP](./ROADMAP.md) → [MILESTONES](./MILESTONES.md)

---

## Every document

### Why — intent

| Document                                | Purpose                                                            | Links to                                                             |
| --------------------------------------- | ------------------------------------------------------------------ | -------------------------------------------------------------------- |
| [VISION](./VISION.md)                   | The problem, the thesis, the north star, single-user→SaaS arc      | CORE_PRINCIPLES, PRODUCT_SPECIFICATION, ROADMAP, SYSTEM_ARCHITECTURE |
| [CORE_PRINCIPLES](./CORE_PRINCIPLES.md) | Non-negotiable product (P1–P7) and engineering (E1–E6) commitments | VISION, DOMAINS, XP_SYSTEM, VIRTUE_SYSTEM, adr/                      |

### What — the product

| Document                                            | Purpose                                                                                  | Links to                                                                 |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) | Capability index, core loop, surfaces, non-goals, open questions                         | every subsystem doc, USER_FLOWS, ROADMAP                                 |
| [USER_FLOWS](./USER_FLOWS.md)                       | Onboarding, daily loop, quest lifecycle, reflection, level-up, course-correction, export | CORE_PRINCIPLES, QUEST_SYSTEM, XP_SYSTEM, MEMORY_SYSTEM, ML_ARCHITECTURE |
| [ROADMAP](./ROADMAP.md)                             | Phased themes and sequencing rationale                                                   | MILESTONES, PRODUCT_SPECIFICATION, VISION                                |
| [MILESTONES](./MILESTONES.md)                       | Concrete deliverables M0–M10 with acceptance criteria                                    | ROADMAP, DOMAINS, DATABASE, USER_FLOWS                                   |

### The model — domain

| Document                | Purpose                                                            | Links to                                       |
| ----------------------- | ------------------------------------------------------------------ | ---------------------------------------------- |
| [DOMAINS](./DOMAINS.md) | Bounded contexts, aggregates, invariants, **ubiquitous language**  | EVENTS, DATABASE, all subsystem docs, adr/0006 |
| [EVENTS](./EVENTS.md)   | Event catalogue, naming rules, the `QuestCompleted` flow, delivery | DOMAINS, SYSTEM_ARCHITECTURE, XP_SYSTEM        |

### Subsystems — mechanics

| Document                            | Purpose                                                              | Links to                                                                 |
| ----------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [QUEST_SYSTEM](./QUEST_SYSTEM.md)   | Quest types, lifecycle, AI generation, difficulty & load, rewards    | VIRTUE_SYSTEM, XP_SYSTEM, SKILL_SYSTEM, AI_ARCHITECTURE, ML_ARCHITECTURE |
| [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md) | Virtue taxonomy, standing, decay, the **sin-framing tension**        | XP_SYSTEM, QUEST_SYSTEM, CORE_PRINCIPLES                                 |
| [XP_SYSTEM](./XP_SYSTEM.md)         | XP sources, virtue weighting, the level curve, anti-inflation        | VIRTUE_SYSTEM, QUEST_SYSTEM, DATABASE, CORE_PRINCIPLES                   |
| [SKILL_SYSTEM](./SKILL_SYSTEM.md)   | Mastery bands, logarithmic gain, decay, prerequisite trees           | QUEST_SYSTEM, XP_SYSTEM, VIRTUE_SYSTEM                                   |
| [MEMORY_SYSTEM](./MEMORY_SYSTEM.md) | Episodic/semantic/reflective memory, hybrid retrieval, consolidation | AI_ARCHITECTURE, DATABASE, EVENTS, adr/0007                              |

### How — technical

| Document                                        | Purpose                                                                   | Links to                                               |
| ----------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------ |
| [SYSTEM_ARCHITECTURE](./SYSTEM_ARCHITECTURE.md) | Dependency Rule, repo layout, request lifecycle, topology, **known gaps** | DOMAINS, DATABASE, EVENTS, adr/0002, adr/0006          |
| [DATABASE](./DATABASE.md)                       | Logical model, ERD, append-only tables, pgvector, indexing                | DOMAINS, MEMORY_SYSTEM, adr/0007, adr/0008             |
| [AI_ARCHITECTURE](./AI_ARCHITECTURE.md)         | Provider ports, AI roles, routing, context assembly, safety, cost         | MEMORY_SYSTEM, QUEST_SYSTEM, ML_ARCHITECTURE, adr/0004 |
| [ML_ARCHITECTURE](./ML_ARCHITECTURE.md)         | LLM-vs-ML split, models, features, lifecycle, burnout detection           | AI_ARCHITECTURE, QUEST_SYSTEM, EVENTS, adr/0004        |

### Decisions

|                                                                                              |                                                                                                          |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| [adr/README](./adr/README.md)                                                                | Index, when to write one, process                                                                        |
| [adr/template](./adr/template.md)                                                            | The ADR template                                                                                         |
| [0001](./adr/0001-record-architecture-decisions.md)–[0010](./adr/0010-polyglot-git-hooks.md) | Recorded decisions (tooling, uv, AI/ML layout, licence, DDD, pgvector, persistence split, config, hooks) |

---

## Conventions

- **Reference, never duplicate.** Each fact has one home; other documents link to
  it. Duplicated content diverges, and then nobody knows which copy is true.
- **Docs change in the same PR as the behaviour** they describe.
- **Open questions are recorded**, not invented away. An honest "undecided" beats
  a confident guess.
- **Design statements say why**, and name the alternative they beat.

Process: [`.claude/documentation.md`](../.claude/documentation.md).
