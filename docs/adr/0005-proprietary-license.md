# 0005. Proprietary (UNLICENSED) licensing

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering / product owner

## Context

Forge is intended to become a commercial SaaS ([VISION](../VISION.md)). At
repository-creation time we must choose a licence, and the choice is far easier to
make correctly now than to change later: once code is published under a permissive
licence, that grant is irrevocable for the versions released under it.

## Decision

The repository is **proprietary**. All rights reserved.

- `LICENSE` contains a proprietary notice.
- Root `package.json`: `"license": "UNLICENSED"`, `"private": true`.
- All internal packages are marked `private` / `UNLICENSED`.

## Rationale

- Forge's differentiator is its **product model** — the virtue and progression
  design in `forge-domain` — not any individual technical trick. Publishing it
  permissively would give away exactly the asset the business rests on.
- `"private": true` also acts as a **safety interlock**: an accidental
  `npm publish` fails rather than leaking the codebase.
- The decision is **reversible in the open direction**. We can always open-source
  later (fully, or open-core); we cannot un-publish. Choosing the closed default
  preserves optionality.
- No third-party contribution model is needed today — the project is single-team.

## Alternatives considered

| Option                  | Why not                                                                                                                    |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| MIT                     | Maximum adoption, but permits anyone to run a competing hosted Forge. Wrong for a product whose value is its design        |
| Apache-2.0              | Same giveaway as MIT, plus a patent grant we have no reason to make yet                                                    |
| AGPL-3.0                | Copyleft would deter SaaS competitors, but complicates our own commercial licensing and enterprise adoption later          |
| BUSL / source-available | Genuinely interesting for a future open-core move, but adds licensing complexity with no benefit while the repo is private |

## Consequences

**Positive**

- The core product model stays proprietary while the business is established.
- Publishing accidents are blocked by tooling.
- Future licensing options remain fully open.

**Negative / costs accepted**

- No community contributions, no external code review, no open-source goodwill.
- We must still honour the licences of our **dependencies** — being proprietary
  does not exempt us from third-party obligations.
- Some developers prefer working in the open; this is a real recruiting cost.

**Follow-ups**

- Add third-party licence review (and attribution where required) before public
  launch — tracked in [MILESTONES M10](../MILESTONES.md#m10--multi-user--saas-).

## Revisit when

We decide to pursue an open-core strategy, or want community contributions to
non-differentiating parts (e.g. the shared config packages) — either of which
warrants a superseding ADR.
