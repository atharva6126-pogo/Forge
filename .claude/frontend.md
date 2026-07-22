# Frontend conventions

Next.js 15 (App Router) · React 19 · TypeScript · Tailwind · shadcn/ui ·
TanStack Query · Framer Motion. Design intent: [ux.md](./ux.md).

## Structure

```
apps/web/src/
  app/           App Router: layout · page · providers · globals.css
  components/ui/ shadcn primitives (generated/owned locally)
  components/    Feature components
  lib/           utils (cn), API client, query helpers
  test/          Vitest setup
apps/web/e2e/    Playwright specs
packages/ui/     Primitives shared beyond the web app
```

**`packages/ui` vs `apps/web/src/components/ui`:** shadcn primitives stay in the
app (that's the shadcn model — you own the code). Promote to `packages/ui` only
when something is genuinely needed by another surface. Don't pre-emptively share.

## Server vs client components

- **Default to Server Components.** Add `"use client"` only when you need state,
  effects, browser APIs, or event handlers.
- Push `"use client"` to the leaves — a client boundary near the root drags the
  whole tree into the bundle.
- Framer Motion and TanStack Query hooks require client components.

## Data fetching

- **TanStack Query** for all server state. Don't mirror it into `useState`.
- Query keys are structured arrays: `["quests", { status: "active" }]`.
- Validate every response with **Zod** at the boundary — treat API data as
  `unknown` until parsed.
- One `QueryClient` per session (already wired in `app/providers.tsx`).

## Styling

- **Tailwind utilities only** — no CSS modules, no styled-components.
- Use the **semantic tokens** (`bg-background`, `text-muted-foreground`,
  `border-border`), never raw colours like `bg-slate-900`. Tokens are what make
  dark mode and future re-theming work.
- Merge classes with `cn()` (`@/lib/utils`).
- Variants via `class-variance-authority`, following the `button.tsx` pattern.

## Components

- Named exports; `PascalCase` component in a `kebab-case.tsx` file.
- Props typed as an explicit `interface`; no `React.FC`.
- Forward refs on primitives that wrap a DOM element.
- Accessibility is not optional: semantic elements, labels, visible focus, real
  keyboard support. A component that only works with a mouse is unfinished.

## Motion

Framer Motion for meaningful transitions only — entrance, state change,
level-up punctuation. Keep it short (≈150–400ms) and honour
`prefers-reduced-motion`. Animation must never gate interaction.

## Environment

Only via `env.mjs` (validated). **Never `process.env` directly.** Client-visible
values must be `NEXT_PUBLIC_*`
([`docs/adr/0009`](../docs/adr/0009-config-validation-both-edges.md)).

## Testing

- **Vitest + Testing Library** for components — assert behaviour through the
  accessible tree (`getByRole`), not implementation details.
- **Playwright** for user journeys from [`docs/USER_FLOWS.md`](../docs/USER_FLOWS.md).
- `test` (Vitest) is separate from `test:e2e` (Playwright) so unit runs never
  need browsers.

## Commands

```bash
pnpm --filter @forge/web dev
pnpm --filter @forge/web test
pnpm --filter @forge/web test:e2e   # needs: pnpm exec playwright install
pnpm --filter @forge/web type-check
```
