# Forge API

The Forge HTTP backend (FastAPI). This app is the **composition root**: it wires
together settings, logging, persistence, and routers, and holds no business logic
of its own. Rules live in [`forge-domain`](../../packages/forge-domain);
infrastructure in [`forge-core`](../../packages/forge-core).

See [`docs/SYSTEM_ARCHITECTURE.md`](../../docs/SYSTEM_ARCHITECTURE.md) and
[`.claude/backend.md`](../../.claude/backend.md).

## Run locally

```bash
# from the repo root
uv sync --all-packages
make docker-up                       # Postgres (pgvector) + Redis
uv run uvicorn forge_api.main:app --reload --app-dir apps/api/src
# -> http://localhost:8000/health  and  /docs
```

## Migrations (Alembic)

Alembic targets `forge_core.db.base.Base.metadata`. No migrations exist yet.

```bash
cd apps/api
uv run alembic revision --autogenerate -m "message"
uv run alembic upgrade head
```

## Tests

```bash
uv run pytest apps/api
```
