# Documentation rules

`docs/` is the **source of truth** for what Forge is and why. Code implements it.
When code and docs disagree, that is a bug — surface it, don't silently pick a
side.

## The three layers

| Layer                      | Answers                         | Lives in        |
| -------------------------- | ------------------------------- | --------------- |
| **Product & architecture** | _What_ Forge is, _how_ it works | `docs/*.md`     |
| **Decisions**              | _Why_ it is this way            | `docs/adr/*.md` |
| **Working rules**          | _How_ to build in this repo     | `.claude/*.md`  |

Map of all documents: [`docs/README.md`](../docs/README.md).

## Core rules

1. **Reference, never duplicate.** Each fact has exactly one home. Link to it.
   Duplicated content diverges, and then nobody knows which copy is true.
2. **Docs change in the same PR as the behaviour.** A PR that changes the XP curve
   and not `docs/XP_SYSTEM.md` is incomplete.
3. **Record open questions.** An honest "we haven't decided the decay rate" is far
   more useful than a confident invention.
4. **Explain the reasoning.** Every significant design statement says _why_, and
   names the alternative it beat.
5. **State the cost.** A documented decision with no downside section is
   propaganda, not documentation.

## Writing style

- Direct and specific. No filler, no marketing voice.
- Second person for instructions; present tense for behaviour.
- Mermaid for flows, states, and relationships — a diagram beats three paragraphs.
- Tables for comparisons and enumerations.
- Every doc opens with a status/audience line and links to related documents.

## ADRs

Write one when a decision is expensive to reverse, constrains future work, will
be questioned later, or changes a previous ADR. Product-shaping decisions count —
the virtue taxonomy and XP curve are ADR territory.

Process and template: [`docs/adr/README.md`](../docs/adr/README.md).

**Never edit an accepted ADR's decision.** Supersede it with a new one. The record
of what we once believed is the point.

### For agents specifically

If you believe an architectural or product decision should change:

1. **Say so, with reasoning.**
2. **Propose an ADR.**
3. **Do not silently implement the change.**

Quietly "improving" a deliberate trade-off is the single most damaging thing an
agent can do to this repository. The layering is inconvenient on purpose.

## Code documentation

- Docstrings on every public Python module, class, and function.
- For domain skeletons, document the **invariants** even when the body is deferred
  — the docstring is the specification the implementation must satisfy.
- Use `TODO(domain):` / `TODO(persistence):` with a doc reference, never a bare
  `TODO`.
- Comments explain _why_. The code already says what.

## Keeping docs honest

- Cross-reference links must resolve. Broken links are broken docs.
- Mark status: `Living document`, or a clear `STATUS:` note on skeletons.
- When something becomes untrue, fix it immediately — a doc that's _mostly_ right
  is more dangerous than no doc, because it gets trusted.
