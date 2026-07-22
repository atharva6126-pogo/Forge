# syntax=docker/dockerfile:1
#
# Multi-stage image for the Forge web client. Build context is the REPO ROOT (see
# docker-compose.yml) so workspace packages resolve. Uses Next.js standalone
# output and runs as a non-root user.

# ---- Base -------------------------------------------------------------------
FROM node:22-slim AS base
ENV PNPM_HOME=/pnpm PATH="/pnpm:$PATH"
RUN corepack enable
WORKDIR /app

# ---- Builder ----------------------------------------------------------------
FROM base AS builder

# Copy workspace manifests first for dependency-layer caching.
COPY pnpm-lock.yaml pnpm-workspace.yaml package.json turbo.json .npmrc ./
COPY apps/web/package.json apps/web/
COPY packages/ui/package.json packages/ui/
COPY packages/config-eslint/package.json packages/config-eslint/
COPY packages/config-typescript/package.json packages/config-typescript/
RUN pnpm install --frozen-lockfile

# Build the web app (and its workspace deps).
COPY . .
RUN pnpm --filter @forge/web build

# ---- Runner -----------------------------------------------------------------
FROM base AS runner
ENV NODE_ENV=production
RUN groupadd --system nodejs && useradd --system --gid nodejs nextjs

COPY --from=builder --chown=nextjs:nodejs /app/apps/web/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/apps/web/.next/static ./apps/web/.next/static
COPY --from=builder --chown=nextjs:nodejs /app/apps/web/public ./apps/web/public

USER nextjs
EXPOSE 3000
ENV PORT=3000 HOSTNAME=0.0.0.0
CMD ["node", "apps/web/server.js"]
