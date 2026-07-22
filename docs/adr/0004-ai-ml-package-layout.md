# 0004. AI/ML as port packages with optional heavy extras

- **Status:** Accepted
- **Date:** 2026-07-22
- **Deciders:** Founding engineering

## Context

Forge depends on LLM providers (OpenAI, Anthropic, local models) and an ML stack
(scikit-learn, XGBoost, PyTorch). Two forces pull against each other:

1. **Vendor volatility.** AI providers change pricing, deprecate models, and alter
   behaviour on their own schedule. Code written directly against a vendor SDK
   becomes a liability, and the product's differentiator — the virtue and
   progression model — must not be entangled with it.
2. **Dependency weight.** PyTorch alone is hundreds of megabytes and
   platform/accelerator specific. If every developer and every CI job must install
   it to run a domain unit test, the feedback loop is ruined.

## Decision

Two dedicated packages that contain **ports only**:

- **`forge-ai`** — `LLMProvider` and `EmbeddingModel` ABCs plus vendor-neutral
  request/response types. Base dependencies: **none**.
- **`forge-ml`** — a generic `Model[TFeatures, TTarget, TPrediction]` port.
  Base dependencies: **none**.

Heavy libraries are declared as **optional extras**:

```toml
# forge-ai
[project.optional-dependencies]
openai = ["openai>=…"]; anthropic = ["anthropic>=…"]; embeddings = ["sentence-transformers>=…"]

# forge-ml
[project.optional-dependencies]
sklearn = [...]; xgboost = [...]; torch = [...]
```

Concrete adapters are installed and wired only where they actually run — at the
composition root (`apps/api`).

## Rationale

- **The port is the contract.** Everything upstream depends on an interface we
  control, so swapping providers, adding a fallback, or routing per task is a
  wiring change ([AI_ARCHITECTURE](../AI_ARCHITECTURE.md#model-routing)).
- **A lean default install.** `uv sync` never downloads PyTorch. Domain tests run
  in seconds. CI stays cheap.
- **Honest dependency declaration.** The extras still _document_ the full intent —
  we are not hiding what the system uses, only deferring when it is installed.
- **Testability.** Fakes implementing the port let AI-dependent code be tested
  with no network and no keys, which is why CI can forbid live API calls.
- Serves [E1](../CORE_PRINCIPLES.md#e1--the-dependency-rule) — AI and ML are outer
  adapters, never business rules.

## Alternatives considered

| Option                                     | Why not                                                                                    |
| ------------------------------------------ | ------------------------------------------------------------------------------------------ |
| Call SDKs directly from `apps/api`         | Vendor lock-in; untestable without network; rules leak into prompts                        |
| One `forge-intelligence` package for AI+ML | Conflates language tasks with numeric ones; forces one dependency profile on both          |
| Heavy libs as required dependencies        | Every developer and CI job pays the PyTorch tax                                            |
| LangChain (or similar) as the abstraction  | A large dependency with its own churn and opinions; we need a narrow port, not a framework |

## Consequences

**Positive**

- Provider swaps and multi-provider routing are configuration.
- Fast installs; fast domain tests; cheap CI.
- Vendor-neutral types (`CompletionResponse` carries token counts) make cost
  accounting possible from day one.

**Negative / costs accepted**

- Extras must be installed explicitly where adapters run — a real footgun if the
  deployment manifest is wrong. Mitigated by failing loudly at composition time.
- The port is a lowest-common-denominator surface; genuinely vendor-specific
  features need a deliberate extension rather than a passthrough.
- More indirection to read through when debugging.

**Follow-ups**

- Document required extras per deployment target.
- Golden-set evaluation harness against fakes ([AI_ARCHITECTURE](../AI_ARCHITECTURE.md#evaluation)).

## Revisit when

A vendor-specific capability becomes strategically important enough that the
neutral port actively holds the product back.
