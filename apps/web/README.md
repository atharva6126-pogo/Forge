# Forge Web

The Forge web client (Next.js App Router, TypeScript, Tailwind, shadcn/ui,
TanStack Query, Framer Motion). At scaffold time this is a **landing shell** — no
product features. See [`.claude/frontend.md`](../../.claude/frontend.md) and
[`docs/USER_FLOWS.md`](../../docs/USER_FLOWS.md).

## Develop

```bash
# from the repo root
pnpm install
pnpm --filter @forge/web dev      # http://localhost:3000
```

## Test

```bash
pnpm --filter @forge/web test      # Vitest (unit/component)
pnpm --filter @forge/web test:e2e  # Playwright (requires: pnpm exec playwright install)
```

## Environment

Copy `.env.example` to `.env.local`. Variables are validated by `env.mjs`.
