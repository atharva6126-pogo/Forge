# AI Architecture

> **Status:** Living document · **Audience:** engineering · **See also:** [MEMORY_SYSTEM](./MEMORY_SYSTEM.md) · [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [ML_ARCHITECTURE](./ML_ARCHITECTURE.md) · [adr/0004](./adr/0004-ai-ml-package-layout.md)

How Forge uses LLMs — and, more importantly, how it avoids being owned by them.

## The governing constraint

**No business rule may live in a prompt.** Prompts are outer-layer configuration,
as replaceable as a database driver. The virtue model, XP curve, and quest
lifecycle live in `forge-domain` where they are testable and permanent.

This matters because AI vendors change pricing, deprecate models, and alter
behaviour on their own schedule. A product whose rules live in prompt strings is a
product that breaks when someone else ships a model update.

## Package layout

`forge-ai` defines **ports only** — `LLMProvider` and `EmbeddingModel` abstract
base classes plus vendor-neutral request/response types. The base install has
**zero heavy dependencies**; `openai`, `anthropic`, and local embedding stacks are
_optional extras_ installed only where an adapter actually runs
([adr/0004](./adr/0004-ai-ml-package-layout.md)).

```mermaid
flowchart LR
    APP["apps/api<br/>(composition root)"] --> PORT["forge-ai ports<br/>LLMProvider · EmbeddingModel"]
    PORT -.implemented by.-> OA["OpenAI adapter"]
    PORT -.implemented by.-> AN["Anthropic adapter"]
    PORT -.implemented by.-> LO["Local model adapter"]
```

Everything upstream depends on the _port_. Swapping or adding a provider is a
wiring change at the composition root.

## AI roles

Forge does not have "an AI". It has several narrow jobs, each with its own prompt,
model tier, and evaluation criteria:

| Role                       | Job                                           | Needs                            | Tier         |
| -------------------------- | --------------------------------------------- | -------------------------------- | ------------ |
| **Coach**                  | Conversational guidance grounded in memory    | Deep context, strong reasoning   | Frontier     |
| **Quest generator**        | Propose `DRAFT` quests from identity + gaps   | Structured output, good judgment | Mid–frontier |
| **Reflection synthesiser** | Turn a period of events into honest narrative | Long context, care with tone     | Frontier     |
| **Memory distiller**       | Promote episodes → semantic facts             | Cheap, high volume               | Small        |
| **Classifier/tagger**      | Tag virtues, estimate difficulty              | Cheap, structured                | Small        |

**Why split roles:** it lets us route the 80% of calls that are trivial to a cheap
model, keeps prompts small and testable, and means a regression in one role can't
degrade the others.

## Model routing

Routing is **config, not code**: role → model, with fallbacks. Selection weighs
capability, latency, cost, and privacy. Consequences:

- The Coach can use a frontier model while tagging uses a small one.
- A provider outage falls back without a deploy.
- A privacy-sensitive user can route _everything_ to local models.

## Context assembly

Every LLM call is built from an explicit, budgeted context — never "throw
everything in":

```mermaid
flowchart TB
    S["System prompt<br/>(role, boundaries, tone)"] --> A["Assembler"]
    I["Identity + core values"] --> A
    ST["Current standing<br/>virtues · level · active quests"] --> A
    M["Retrieved memories<br/>(hybrid-scored)"] --> A
    U["User message"] --> A
    A --> BUD{"Token budget"}
    BUD --> LLM["LLMProvider port"]
```

Rules:

1. **Budget first.** Each section gets a token allocation; retrieval is truncated
   to fit, never the system prompt or identity.
2. **Identity always survives.** If context must be cut, memories go first —
   coaching without identity is generic advice.
3. **Structured over prose** for state (standings, quests) — cheaper and less
   ambiguous than narrative.
4. **Provenance retained** so the UI can show which memories informed a response.

Retrieval scoring is specified in [MEMORY_SYSTEM](./MEMORY_SYSTEM.md#retrieval).

## Structured output

Anything that mutates domain state (quest generation, tagging) must return
**validated structured output** — schema-constrained, parsed into a Pydantic model
at the boundary, rejected and retried on failure.

Crucially, generated quests enter as `DRAFT` and require user acceptance
([QUEST_SYSTEM](./QUEST_SYSTEM.md#generation)). **The LLM never writes directly to
the domain.** Validation failure is an expected path, not an exception.

## Safety

Forge deals with people's fears, failures, and self-worth. Boundaries are
explicit:

- **Not a therapist, doctor, or crisis service.** The system prompt states this,
  and the Coach surfaces real resources when it detects distress — it does not
  attempt treatment.
- **No diagnosis** of mental or physical health conditions.
- **No moral judgment.** Sins are friction patterns, never verdicts
  ([VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md#the-sin-framing-a-deliberate-tension)).
- **No manipulation.** The AI must not use guilt, urgency, or streak-anxiety to
  drive engagement ([P3](./CORE_PRINCIPLES.md#p3--anti-gamification-integrity)).
- **Honesty over comfort — with care.** If the user is stagnating, the Coach says
  so kindly ([P2](./CORE_PRINCIPLES.md#p2--honest-measurement)). Flattery is a
  failure mode, not a feature.
- **Prompt-injection defence.** User content is data, never instructions;
  retrieved memory is delimited and never granted authority over the system prompt.

## Cost control

- Role-based routing (most calls hit small models).
- Prompt caching for the stable prefix (system prompt + identity).
- Batched embeddings.
- Aggressive context budgeting.
- Per-user cost accounting from day one — `CompletionResponse` carries
  `input_tokens`/`output_tokens` precisely so this is measurable before it's a
  problem.

## Local models

A first-class option, not a fallback. For a product built on
[data sovereignty](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default),
"your memory never leaves your machine" is a genuine differentiator. Embeddings
are the first candidate: high volume, low complexity, excellent local quality.

## Evaluation

AI behaviour must be testable or it will regress silently:

- **Golden-set tests** — fixed inputs, asserted properties of output (a generated
  quest is bounded, tagged, and non-duplicative).
- **Structured-output contract tests** — schema conformance under adversarial input.
- **Regression suite on prompt change** — prompts are versioned artifacts.
- **No live API calls in CI** — adapters are faked against the port; that is
  precisely what the port is for.

## Open questions

1. Do we need an agentic loop (multi-step tool use) for the Coach, or is
   retrieval + single-shot sufficient? Start simple; revisit with an ADR.
2. Should users bring their own API keys (BYOK)?
3. How much prompt transparency should be exposed to the user?
