# Database & Logical Data Model

> **Status:** Living document · **Audience:** engineering · **See also:** [DOMAINS](./DOMAINS.md) · [MEMORY_SYSTEM](./MEMORY_SYSTEM.md) · [adr/0007](./adr/0007-postgresql-pgvector.md) · [adr/0008](./adr/0008-domain-vs-persistence-separation.md)

This is the **logical** model — the shape of stored data and why. It is not a
migration and not a schema dump. No migrations exist yet; Alembic is wired and
autogenerates against `forge_core.db.base.Base.metadata`.

## Two models, on purpose

|             | Domain model          | Persistence model             |
| ----------- | --------------------- | ----------------------------- |
| Lives in    | `forge-domain`        | `forge-core/db/models`        |
| Shaped by   | business rules        | storage concerns              |
| Knows about | nothing external      | columns, indexes, nullability |
| Example     | `Character` aggregate | `CharacterModel` row          |

Repository **adapters** translate between them. The domain never sees a row; the
database never dictates a rule. Rationale: [adr/0008](./adr/0008-domain-vs-persistence-separation.md).

The cost is real (mapping code), and we accept it because the alternative —
Active-Record-style aggregates — is what makes long-lived products impossible to
refactor.

## Why PostgreSQL + pgvector

One store for relational data **and** embeddings. Forge's memory retrieval needs
vector similarity, but it also needs strong relational integrity for progression
data. Running a separate vector database would add an operational component and a
consistency problem (two stores to keep in sync) for no benefit at our scale.
Full reasoning: [adr/0007](./adr/0007-postgresql-pgvector.md).

## Entity relationships

```mermaid
erDiagram
    CHARACTER ||--|| IDENTITY : "has current"
    CHARACTER ||--o{ VIRTUE_STANDING : "cultivates"
    CHARACTER ||--o{ SIN_RECORD : "records"
    CHARACTER ||--o{ XP_LEDGER_ENTRY : "earns"
    CHARACTER ||--o{ QUEST : "undertakes"
    CHARACTER ||--o{ SKILL_PROGRESS : "develops"
    CHARACTER ||--o{ MEMORY_ITEM : "remembers"
    CHARACTER ||--o{ REFLECTION : "performs"
    SKILL ||--o{ SKILL_PROGRESS : "tracked by"
    SKILL ||--o{ SKILL_PREREQUISITE : "requires"
    QUEST ||--o{ QUEST_REWARD : "yields"
    QUEST }o--o{ SKILL : "advances"
    MEMORY_ITEM ||--|| EMBEDDING : "indexed by"
    DOMAIN_EVENT }o--|| CHARACTER : "scoped to"
```

## Tables (logical)

Every user-owned table carries `character_id` — the tenancy key. Single-user
today, [tenant #1 of many](./CORE_PRINCIPLES.md#e6--build-for-tenant-1-of-many)
tomorrow.

| Table                 | Purpose                          | Notable columns                                                 |
| --------------------- | -------------------------------- | --------------------------------------------------------------- |
| `characters`          | The central aggregate            | `id`, `identity_statement`, `created_at`                        |
| `identities`          | Identity history (append-only)   | `character_id`, `statement`, `core_values`, `valid_from`        |
| `virtue_standings`    | Current standing per virtue      | `character_id`, `kind`, `score`, `updated_at`                   |
| `sin_records`         | Recorded friction patterns       | `character_id`, `kind`, `severity`, `occurred_at`               |
| `quests`              | Quest aggregate                  | `id`, `character_id`, `title`, `status`, `difficulty`, `due_at` |
| `quest_rewards`       | XP/virtue/skill yield of a quest | `quest_id`, `xp`, `virtue_kind`, `skill_id`                     |
| `skills`              | Skill catalogue                  | `id`, `name`, `description`                                     |
| `skill_prerequisites` | Skill tree edges                 | `skill_id`, `requires_skill_id`                                 |
| `skill_progress`      | Per-character mastery            | `character_id`, `skill_id`, `mastery`, `last_practised_at`      |
| `xp_ledger`           | **Append-only** XP entries       | `character_id`, `amount`, `virtue_kind`, `source_event_id`      |
| `memory_items`        | Episodic/semantic memory         | `character_id`, `kind`, `content`, `salience`, `occurred_at`    |
| `memory_embeddings`   | Vectors for retrieval            | `memory_item_id`, `embedding vector(N)`, `model`                |
| `reflections`         | Reflection ritual outputs        | `character_id`, `period_start`, `period_end`, `summary`         |
| `domain_events`       | Event log / outbox               | `event_id`, `name`, `payload`, `occurred_at`, `dispatched_at`   |

### Design decisions worth defending

- **`xp_ledger` is append-only.** A character's total XP is a _derived_ sum, never
  a mutable counter. This makes XP auditable ("why do I have this level?") and is
  the structural expression of
  [honest measurement](./CORE_PRINCIPLES.md#p2--honest-measurement). A cached
  total may be denormalised later — as an optimisation, not a source of truth.
- **`identities` is append-only history.** Seeing how your self-concept evolved
  _is_ the product. Overwriting it would destroy the most valuable signal Forge has.
- **`virtue_standings` stores current state, not history.** History is
  reconstructible from the event log; storing a row per change per virtue would
  bloat for little gain. Revisit if trend queries get expensive.
- **`domain_events` doubles as the outbox** (`dispatched_at IS NULL` = pending),
  which is why [EVENTS](./EVENTS.md#delivery--reliability) can move to
  at-least-once delivery without a schema change.
- **Embeddings live in their own table**, not a column on `memory_items`, so the
  embedding model can change (different dimensionality) without rewriting memory
  rows. `model` is stored per row for exactly this reason.

## Indexing strategy

| Index                                                   | On                  | Why                                     |
| ------------------------------------------------------- | ------------------- | --------------------------------------- |
| `(character_id, status, due_at)`                        | `quests`            | The daily dashboard query               |
| `(character_id, created_at DESC)`                       | `xp_ledger`         | Recent-activity and totals              |
| `(character_id, kind)`                                  | `virtue_standings`  | Direct standing lookup                  |
| HNSW on `embedding`                                     | `memory_embeddings` | Approximate nearest-neighbour retrieval |
| `(dispatched_at)` partial `WHERE dispatched_at IS NULL` | `domain_events`     | Outbox drain                            |

HNSW (not IVFFlat) because Forge's memory corpus is modest per user and HNSW
gives better recall without a training step. Revisit if corpora grow large.

## Conventions

- UUID primary keys (generated in the domain, not the database — the domain must
  be able to create a valid aggregate without a round-trip).
- `timestamptz` everywhere; UTC only.
- Enums stored as text with a check constraint — readable in `psql`, and adding a
  virtue doesn't require a type migration dance.
- Soft-delete only where the product needs recovery; otherwise delete for real
  (see [P6 data sovereignty](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default)).

## Migration policy

Alembic autogenerates, humans review. Every migration must be reversible or
explicitly documented as irreversible. See [.claude/database.md](../.claude/database.md)
for the working procedure.
