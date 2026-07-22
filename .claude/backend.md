# Backend conventions

FastAPI · Pydantic · SQLAlchemy · uv. Placement rules: [architecture.md](./architecture.md).

## Layer responsibilities

| Package                 | May contain                                               | Must NOT contain         |
| ----------------------- | --------------------------------------------------------- | ------------------------ |
| `forge-domain`          | Aggregates, value objects, events, domain services, ports | Any third-party import   |
| `forge-core`            | Settings, logging, ORM models, repository adapters        | Business rules           |
| `forge-ai` / `forge-ml` | Ports + neutral types                                     | Vendor SDKs in base deps |
| `apps/api`              | Routes, DI wiring, DTOs, app factory                      | Business rules           |

## FastAPI

- Build the app with the `create_app()` factory in `forge_api.main`. Don't add
  module-level state that a test can't isolate.
- **Routes are thin**: parse input → call a use case → map result to a DTO. If a
  route contains a product rule, it's in the wrong layer.
- One route module per resource under `forge_api/api/routes/`, mounted in
  `router.py`.
- Dependencies (session, repositories, providers) via `Depends`. Wire concrete
  adapters at the composition root only.
- `async def` throughout — the stack is async end to end.

## Pydantic

- Pydantic models are **DTOs and settings only**, never domain objects
  ([`docs/adr/0006`](../docs/adr/0006-ddd-and-dependency-rule.md)).
- Separate request and response models; never accept a domain object over the wire.
- Config via `forge_core.config.Settings` / `get_settings()`. Never `os.environ`.

## SQLAlchemy

- SQLAlchemy 2.0 style: `Mapped[...]` + `mapped_column(...)`. No legacy `Column`.
- All models inherit `forge_core.db.base.Base` and are imported in
  `forge_core/db/models/__init__.py` so Alembic sees them.
- Async engine/session from `forge_api.db.session`.
- **The ORM never leaves the repository adapter.** Return domain aggregates.
- Load whole aggregates deliberately — watch for N+1.

## Repositories

Port in the domain, adapter in `forge-core`:

```python
# port (forge_domain/…/repository.py)
class QuestRepository(Repository[QuestId, Quest], Protocol): ...

# adapter (forge_core/db/repositories/…)
class SqlAlchemyQuestRepository:
    def __init__(self, session: AsyncSession) -> None: ...
    async def get(self, id: QuestId) -> Quest | None: ...
```

Keep the `if TYPE_CHECKING: _port_check: type[QuestRepository] = SqlAlchemyQuestRepository`
idiom — it makes mypy verify conformance for free.

Repositories deal in **whole aggregates**. Reporting queries are a separate
read-side concern; don't grow the repository into a query service.

## Errors

Domain raises `DomainError` subclasses; `apps/api` maps them to HTTP. Never let a
`DomainError` reach the client raw, and never let a DB exception escape the
adapter.

| Domain                    | HTTP                     |
| ------------------------- | ------------------------ |
| `NotFoundError`           | 404                      |
| `InvariantViolationError` | 409 (or 422 for input)   |
| unexpected                | 500, logged with context |

## Events

Persist, **then** `pull_events()`, then dispatch. Handlers idempotent on
`event_id`. See [`docs/EVENTS.md`](../docs/EVENTS.md).

## Logging

`forge_core.logging.get_logger(__name__)`. Structured, JSON in production. Never
log secrets, API keys, or raw memory content ([security.md](./security.md)).

## Commands

```bash
uv sync --all-packages
uv run uvicorn forge_api.main:app --reload --app-dir apps/api/src
uv run pytest apps/api
uv run mypy            # roots configured in the root pyproject.toml
```
