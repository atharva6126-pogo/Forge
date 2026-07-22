# Forge — unified developer entrypoint.
#
# JS/TS tasks run through Turborepo + pnpm; Python tasks run through uv.
# This Makefile is the single DX surface across both toolchains, so contributors
# never need to remember which tool owns which language. See docs/adr/0002.
.DEFAULT_GOAL := help
SHELL := bash

.PHONY: help
help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

.PHONY: install
install: ## Install all JS and Python dependencies + git hooks
	corepack enable
	pnpm install
	uv sync --all-packages
	pnpm exec husky

.PHONY: dev
dev: ## Run all apps in dev mode (web + api)
	pnpm turbo run dev

.PHONY: build
build: ## Build all JS/TS packages and apps
	pnpm turbo run build

.PHONY: lint
lint: ## Lint everything (eslint + ruff)
	pnpm turbo run lint
	uv run ruff check .

.PHONY: format
format: ## Format everything (prettier + black)
	pnpm format
	uv run black .

.PHONY: format-check
format-check: ## Check formatting without writing (prettier + black)
	pnpm format:check
	uv run black --check .

.PHONY: type-check
type-check: ## Type-check everything (tsc + mypy)
	pnpm turbo run type-check
	uv run mypy

.PHONY: test
test: ## Run all tests (vitest + pytest)
	pnpm turbo run test
	uv run pytest

.PHONY: hooks
hooks: ## (Re)install git hooks
	pnpm exec husky

.PHONY: docker-up
docker-up: ## Start local infrastructure (postgres + redis)
	docker compose up -d db redis

.PHONY: docker-down
docker-down: ## Stop local infrastructure
	docker compose down

.PHONY: clean
clean: ## Remove build artifacts and caches
	pnpm turbo run clean || true
	rm -rf node_modules .turbo
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .venv .mypy_cache .ruff_cache .pytest_cache
