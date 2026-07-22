# Memory System

> **Status:** Living document · **Audience:** engineering + product · **See also:** [AI_ARCHITECTURE](./AI_ARCHITECTURE.md) · [DATABASE](./DATABASE.md) · [EVENTS](./EVENTS.md) · [adr/0007](./adr/0007-postgresql-pgvector.md)

Memory is what makes Forge an _operating system_ rather than a chatbot with a
database. It is the single most important differentiator in the product.

## Why memory is the differentiator

A generic AI assistant restarts from zero every session. It cannot say _"you tried
this in March and abandoned it on day four — want to look at why?"_ That sentence
is the entire value proposition, and it requires durable, retrievable,
user-specific memory.

Long-lived memory is what turns advice into **coaching**.

## Memory types

Forge models three kinds, borrowed from cognitive psychology because the
distinction is genuinely load-bearing:

| Type           | Contains                        | Example                                                                 | Source                    |
| -------------- | ------------------------------- | ----------------------------------------------------------------------- | ------------------------- |
| **Episodic**   | Things that happened, with time | "Completed a 10km run on 2026-03-04; said it felt easier than expected" | Domain events, logs       |
| **Semantic**   | Stable facts about the user     | "Trains best in the morning"; "Fears public speaking"                   | Distilled from episodes   |
| **Reflective** | The user's own interpretations  | Reflection ritual output                                                | User + AI, user-confirmed |

**Why separate them:** episodic memory is _cheap and abundant_, semantic memory is
_expensive and valuable_. Retrieval needs to prefer the latter. Collapsing them
would make the AI drown in trivia while missing the fact that this user hates
mornings.

## Architecture

```mermaid
flowchart TB
    E["Domain events<br/>(QuestCompleted, IdentityRedefined…)"] --> W["Memory writer"]
    U["User input<br/>(logs, reflections, chat)"] --> W
    W --> MI[("memory_items<br/>content · kind · salience")]
    MI --> EMB["Embedding model<br/>(forge-ai port)"]
    EMB --> VEC[("memory_embeddings<br/>pgvector + HNSW")]

    Q["Coach query"] --> RET["Retrieval"]
    VEC -.semantic search.-> RET
    MI -.recency · salience · type filters.-> RET
    RET --> CTX["Assembled context"]
    CTX --> LLM["LLM (forge-ai port)"]
```

Memory is **written from domain events**, not from the UI. That means everything
the system knows is traceable to something that actually happened — memory can't
drift away from the record.

## Retrieval

Naive vector search is not good enough. A memory's usefulness is a blend of:

- **Semantic similarity** — does it relate to what's being discussed?
- **Recency** — recent context usually dominates, but not absolutely.
- **Salience** — a stored importance weight; identity changes and hard-won
  insights outrank routine completions.
- **Type priority** — semantic and reflective memories outrank raw episodes.

```
score = w₁·similarity + w₂·recency_decay + w₃·salience + w₄·type_priority
```

Weights are tunable and will be calibrated empirically ([ML_ARCHITECTURE](./ML_ARCHITECTURE.md)).

**Why hybrid, not pure vector:** pure similarity retrieves the _most alike_ memory,
which is frequently a near-duplicate of something trivial. Coaching needs the
_most useful_ memory. Recency and salience are what encode "useful".

The retrieval result is assembled into a bounded context window with a strict
token budget — see [AI_ARCHITECTURE](./AI_ARCHITECTURE.md#context-assembly).

## Consolidation & forgetting

Without maintenance, memory becomes an ever-growing pile of low-value episodes
that dilute retrieval and inflate cost. Forge therefore runs **consolidation** —
loosely analogous to what sleep does:

1. **Summarise** clusters of related episodes into a higher-level episode
   ("trained consistently through March").
2. **Promote** repeated patterns into semantic memories ("prefers morning
   training") — surfaced to the user for confirmation, never silently asserted.
3. **Demote** salience of episodes that never get retrieved.
4. **Never hard-delete without consent.** Consolidation lowers _retrieval
   priority_; it does not destroy the record.

That last rule is [P6 — data sovereignty](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default).
The user's history is theirs; the system may deprioritise, but it may not
unilaterally erase.

**Open question:** should there be genuine forgetting? A system that remembers
every failure forever may be quietly oppressive — there is a real argument that
the ability to let things go is humane. Deliberately unresolved; requires an ADR.

## Privacy

Memory is the most sensitive data in Forge — it contains fears, failures, and
self-assessment.

- Encrypted at rest; never used to train third-party models.
- Export and delete are first-class operations.
- Content sent to an LLM provider is the **minimum** the task requires; the user
  can see what was sent.
- A "private" flag excludes an item from all AI context.

## Technical notes

- Vectors live in a **separate table** keyed to the memory item, with the model
  name stored per row — so the embedding model can change (including its
  dimensionality) without rewriting memory content.
  See [DATABASE](./DATABASE.md#design-decisions-worth-defending).
- HNSW index for approximate nearest-neighbour search.
- Embedding generation is asynchronous (queued); a memory is written immediately
  and becomes searchable shortly after.
- Local embedding models are a first-class option — for many users, _never
  sending memory to a third party_ is the correct default
  ([AI_ARCHITECTURE](./AI_ARCHITECTURE.md#local-models)).
