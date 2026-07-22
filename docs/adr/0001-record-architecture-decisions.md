# 0001. Record architecture decisions

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

Forge is intended to be maintained for five years or more, largely by a very
small team, with substantial assistance from AI coding agents. Both audiences
share a failure mode: they see _what_ the code does but not _why_ it is that way.

The predictable results are re-litigating settled questions, and — more
dangerously — "cleaning up" a deliberate trade-off because its reason was
invisible. The domain purity rule ([0006](./0006-ddd-and-dependency-rule.md)) is
exactly the kind of constraint that looks like pointless indirection until you
know why it exists.

## Decision

We record significant architectural and product-shaping decisions as **numbered
Architecture Decision Records** in `docs/adr/`, following the process in
[README](./README.md). ADRs are immutable once accepted; changes are made by
writing a superseding ADR.

## Rationale

- Serves [E4 — decisions are recorded](../CORE_PRINCIPLES.md#e4--decisions-are-recorded).
- Plain Markdown in the repo means the reasoning versions with the code and is
  reviewable in the same PR.
- Numbered, immutable records give an honest history: we can see not just what we
  believe now, but what we believed then and what changed our minds.
- AI agents working in this repo are pointed at `docs/adr/` and inherit the
  constraints rather than rediscovering them.

## Alternatives considered

| Option                     | Why not                                                  |
| -------------------------- | -------------------------------------------------------- |
| Wiki / Notion              | Drifts from the code, not reviewed in PRs, rots silently |
| Long-form comments in code | Not discoverable; no cross-cutting decisions             |
| Commit messages only       | Unsearchable in practice; no lifecycle or status         |
| No records                 | The status quo we are explicitly rejecting               |

## Consequences

**Positive**

- Onboarding a new engineer (or agent) is reading, not archaeology.
- Design debates have a natural artifact and end point.

**Negative / costs accepted**

- Writing overhead per significant decision.
- Judgment required about what is "significant"; some decisions will be missed.
- The index must be maintained by hand.

**Follow-ups**

- PR template includes an ADR checkbox.
- `.claude/documentation.md` instructs agents to write ADRs rather than silently
  changing designs.

## Revisit when

The ADR set grows large enough that discovery becomes hard (roughly >50), at which
point we add tooling or a categorised index.
