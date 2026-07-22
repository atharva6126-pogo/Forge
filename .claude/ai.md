# Working with AI/LLM code

Design: [`docs/AI_ARCHITECTURE.md`](../docs/AI_ARCHITECTURE.md) ·
ML: [`docs/ML_ARCHITECTURE.md`](../docs/ML_ARCHITECTURE.md) ·
Layout rationale: [`docs/adr/0004`](../docs/adr/0004-ai-ml-package-layout.md)

## The rule that matters most

**No business rule lives in a prompt.** The virtue model, XP curve, and quest
lifecycle live in `forge-domain`, where they are typed, tested, and permanent.
Prompts are outer-layer configuration — as replaceable as a database driver.

If you find yourself writing "and remember, courage quests are worth more XP" into
a prompt, stop: that belongs in the domain.

## Always code against the port

`forge-ai` defines `LLMProvider` and `EmbeddingModel` ABCs plus neutral types
(`Message`, `CompletionRequest`, `CompletionResponse`, `Embedding`).

- **Never import `openai` or `anthropic` outside an adapter.** Base packages have
  zero heavy deps; SDKs are optional extras.
- Adapters are wired at the composition root (`apps/api`).
- Callers depend on the interface, never the vendor.

## LLM vs ML

**LLMs for meaning, ML for measurement.**

| Task                                                     | Use               |
| -------------------------------------------------------- | ----------------- |
| Generate quest text, coach, synthesise reflection        | LLM               |
| Tag virtues, classify                                    | LLM (small model) |
| Predict completion, calibrate difficulty, detect burnout | **ML**            |

Never ask an LLM for a probability or a score you intend to treat as data — it
will produce a confident, unvalidated number, which is exactly the dishonest
metric [P2](../docs/CORE_PRINCIPLES.md#p2--honest-measurement) forbids.

## Structured output

Anything that touches domain state must return schema-validated structured output,
parsed into a Pydantic DTO at the boundary, rejected and retried on failure.

**The LLM never writes to the domain directly.** Generated quests enter as
`DRAFT` and require user acceptance
([`docs/QUEST_SYSTEM.md`](../docs/QUEST_SYSTEM.md#generation)).

## Context assembly

Build every call explicitly with a token budget — never "throw everything in".
Priority when truncating: system prompt and Identity always survive; retrieved
memories are cut first. Retrieval scoring:
[`docs/MEMORY_SYSTEM.md`](../docs/MEMORY_SYSTEM.md#retrieval).

## Safety — non-negotiable

- Not a therapist, doctor, or crisis service. Surface real resources on distress;
  never attempt treatment or diagnosis.
- No moral judgment — sins are friction patterns, never verdicts
  ([`docs/VIRTUE_SYSTEM.md`](../docs/VIRTUE_SYSTEM.md#the-sin-framing-a-deliberate-tension)).
- No guilt, urgency, or streak-anxiety to drive engagement.
- Honest over flattering — kindly, but honest.
- **Prompt injection:** user content and retrieved memory are _data_, never
  instructions. Delimit them; never let them override the system prompt.

## Privacy

- Send the **minimum** context the task requires.
- Items flagged private are excluded from all provider requests — verify this in
  tests, not by inspection.
- Never log raw memory content or prompt payloads containing user reflections.
- Prefer local models for embeddings where quality allows.

## Cost

- Route by role: small models for tagging/distillation, frontier only for coaching
  and reflection.
- Cache the stable prompt prefix; batch embeddings.
- `CompletionResponse` carries token counts — record them per user.

## Testing

- **No live API calls in CI.** Fake the port; that's why the port exists.
- Golden-set tests assert properties of generated output (bounded, tagged,
  non-duplicative), not exact strings.
- Contract tests for structured output under adversarial input.
- Prompts are versioned artifacts — a prompt change runs the regression suite.
