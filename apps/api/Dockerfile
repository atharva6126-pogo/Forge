# syntax=docker/dockerfile:1
#
# Multi-stage image for the Forge API. Build context is the REPO ROOT (see
# docker-compose.yml) because this app depends on sibling workspace packages.
# uv installs a locked, reproducible environment; the runtime stage is slim and
# runs as a non-root user.

# ---- Builder ----------------------------------------------------------------
FROM python:3.13-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /bin/uv
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never
WORKDIR /app

# Copy manifests first so dependency resolution is cached across code changes.
COPY pyproject.toml uv.lock ./
COPY apps/api/pyproject.toml apps/api/
COPY packages/forge-domain/pyproject.toml packages/forge-domain/
COPY packages/forge-core/pyproject.toml packages/forge-core/
COPY packages/forge-ai/pyproject.toml packages/forge-ai/
COPY packages/forge-ml/pyproject.toml packages/forge-ml/

# Copy sources and install just the API package + its workspace deps (no dev).
COPY packages/ packages/
COPY apps/api/ apps/api/
RUN uv sync --frozen --no-dev --package forge-api

# ---- Runtime ----------------------------------------------------------------
FROM python:3.13-slim AS runtime

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

# Non-root runtime user.
RUN groupadd --system forge && useradd --system --gid forge --create-home forge

WORKDIR /app
COPY --from=builder --chown=forge:forge /app /app
USER forge

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["uvicorn", "forge_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
