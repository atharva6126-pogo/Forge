# 0007. PostgreSQL + pgvector as the single datastore

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

Forge stores two quite different kinds of data:

1. **Relational, integrity-critical** — characters, quests, the append-only XP
   ledger, virtue standings, the event log. These need transactions, constraints,
   and correctness ([DATABASE](../DATABASE.md)).
2. **Vector embeddings** — the [memory system](../MEMORY_SYSTEM.md) retrieves
   memories by semantic similarity, which needs approximate nearest-neighbour
   search.

The reflex in 2026 is to reach for a dedicated vector database. That would mean
two datastores, two operational surfaces, and — critically — a consistency problem:
a memory row and its embedding could diverge, with no transaction spanning both.

## Decision

Use **PostgreSQL with the `pgvector` extension** as the single datastore for both
relational data and embeddings. Locally: `pgvector/pgvector:pg16` via Docker
Compose. **Redis** is used for caching and queues — not as a datastore of record.

Embeddings live in a `memory_embeddings` table keyed to `memory_items`, with the
embedding model name stored per row.

## Rationale

- **One transaction covers both.** A memory and its embedding can be written and
  deleted atomically. With a separate vector DB, "delete my data"
  ([P6](../CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default))
  becomes a distributed-deletion problem — unacceptable for our most sensitive data.
- **One operational surface** — one backup, one restore, one set of credentials,
  one thing to monitor. For a small team this is decisive.
- **Hybrid queries are trivial.** Retrieval scores similarity _and_ recency,
  salience, and type ([MEMORY_SYSTEM](../MEMORY_SYSTEM.md#retrieval)). In one
  database that is a single SQL query; across two it is application-side joining.
- **pgvector is sufficient at our scale.** Per-user memory corpora are thousands
  to low-hundreds-of-thousands of vectors. HNSW in pgvector handles that
  comfortably; dedicated vector DBs earn their keep at scales we will not see for
  years, if ever.
- **Postgres is boring, and that is the point.** Decades of reliability, excellent
  SQLAlchemy/Alembic support, and available everywhere.

Storing embeddings in a separate table (not a column on `memory_items`) means the
embedding model — including its dimensionality — can change without rewriting
memory content.

## Alternatives considered

| Option                                                      | Why not                                                                                                         |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Postgres + dedicated vector DB (Pinecone, Qdrant, Weaviate) | Two stores, no cross-store transactions, distributed deletion, more ops. Justified only at scales we don't have |
| SQLite + `sqlite-vec`                                       | Attractive for local-first, but weak concurrency and a poor fit for the eventual SaaS phase                     |
| MySQL                                                       | No mature, comparable vector support                                                                            |
| Document DB (MongoDB)                                       | Our data is genuinely relational; the XP ledger and event log want constraints and transactions                 |
| In-memory / brute-force similarity                          | Fine for a prototype; does not survive a real memory corpus                                                     |

## Consequences

**Positive**

- Atomic writes and deletes across relational and vector data.
- Single backup/restore story; one system to operate and monitor.
- Hybrid retrieval expressible in SQL.

**Negative / costs accepted**

- Vector search performance ceiling is lower than a specialised engine's; we are
  accepting a scale limit in exchange for simplicity.
- Requires the `pgvector` extension, so a plain managed Postgres without extension
  support is ruled out (most major providers support it).
- Heavy embedding workloads will compete with transactional load on one instance.

**Follow-ups**

- HNSW index on `memory_embeddings.embedding` ([DATABASE](../DATABASE.md#indexing-strategy)).
- Benchmark retrieval latency as the corpus grows; record findings here.

## Revisit when

Per-user vector counts approach millions, retrieval latency breaches its budget
despite tuning, or embedding workload starts degrading transactional performance.
