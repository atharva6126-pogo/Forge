# Security Policy

Forge stores an unusually sensitive category of personal data — a person's goals,
failures, and self-assessment. Security issues are treated accordingly.

## Reporting a vulnerability

**Do not open a public issue for a security vulnerability.**

Report privately via GitHub's **Report a vulnerability** (Security → Advisories),
or email the maintainer directly.

Please include:

- what the issue is and where (file, endpoint, package),
- steps to reproduce or a proof of concept,
- the impact you believe it has,
- any suggested remediation.

You can expect an acknowledgement within a few days and an assessment shortly
after. Please give us a reasonable opportunity to remediate before any public
disclosure.

## Scope

In scope:

- Authentication/authorisation flaws (once auth exists) and tenant-isolation
  failures.
- Exposure of user memory, reflections, or credentials.
- Injection of any kind, including **prompt injection** that grants user content
  authority over system instructions or tools.
- Secret leakage into logs, client bundles, or build artifacts.
- Dependency vulnerabilities with a plausible exploit path in Forge.

Out of scope:

- Findings against a local development setup with default credentials
  (`forge:forge` is a documented local-only default).
- Missing hardening on features documented as not yet built (see below).
- Automated scanner output without a demonstrated impact.

## Known gaps

These are **known and documented**, not vulnerabilities to report:

- No authentication or authorisation layer yet.
- No rate limiting.
- No audit logging.
- No transactional outbox (event delivery has a crash window).

Tracked in [`docs/SYSTEM_ARCHITECTURE.md`](./docs/SYSTEM_ARCHITECTURE.md#known-gaps)
and [`docs/MILESTONES.md`](./docs/MILESTONES.md).

## Practices

- Secrets never committed; only `.env.example` templates are tracked.
- Configuration validated at both edges, with server/client separation enforced at
  build time ([`docs/adr/0009`](./docs/adr/0009-config-validation-both-edges.md)).
- CodeQL runs on `main`, on pull requests, and weekly.
- Lockfiles committed; CI installs frozen.
- Container images build multi-stage and run non-root.

Engineering rules: [`.claude/security.md`](./.claude/security.md).
