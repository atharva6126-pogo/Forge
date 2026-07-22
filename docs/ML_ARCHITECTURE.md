# ML Architecture

> **Status:** Living document · **Audience:** engineering · **See also:** [AI_ARCHITECTURE](./AI_ARCHITECTURE.md) · [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [EVENTS](./EVENTS.md) · [adr/0004](./adr/0004-ai-ml-package-layout.md)

Where LLMs handle language, classical ML handles **patterns in this user's
behaviour over time**. They solve different problems and should not be confused.

## LLM or ML?

| Use                                               | Tool   | Why                                     |
| ------------------------------------------------- | ------ | --------------------------------------- |
| Generating a quest description                    | LLM    | Language, creativity, context           |
| Predicting whether _this_ quest will be completed | **ML** | Numeric, personal, learned from history |
| Writing a reflection narrative                    | LLM    | Language                                |
| Detecting a burnout trend                         | **ML** | Time-series signal                      |
| Tagging a quest's virtues                         | LLM    | Semantic judgment                       |
| Estimating difficulty for this user               | **ML** | Calibrated from outcomes                |

The rule: **LLMs for meaning, ML for measurement.** An LLM asked to "predict
completion probability" produces a confident, unvalidated number — precisely the
kind of dishonest metric [P2](./CORE_PRINCIPLES.md#p2--honest-measurement) forbids.

## Package layout

`forge-ml` defines a single generic **port**:

```python
Model[TFeatures, TTarget, TPrediction]  # fit · predict · save · load
```

The base install has **zero heavy dependencies**. scikit-learn, XGBoost, and
PyTorch are _optional extras_ — torch in particular is large and
platform-specific, so making it optional keeps `uv sync` fast for everyone who
isn't training models ([adr/0004](./adr/0004-ai-ml-package-layout.md)).

Callers depend on the port, never on a library. Re-implementing a model
(sklearn → PyTorch) touches no caller.

## The models

| Model                          | Predicts                                        | Family                      | Status |
| ------------------------------ | ----------------------------------------------- | --------------------------- | ------ |
| **Difficulty calibrator**      | Effective difficulty of a quest _for this user_ | Gradient boosting (XGBoost) | v2     |
| **Completion likelihood**      | P(complete \| quest, context)                   | Gradient boosting           | v2     |
| **Burnout / anomaly detector** | Unsustainable-load signal                       | Time-series + rules         | v2     |
| **Quest recommender**          | Ranking of candidate quests                     | Learning-to-rank            | v3     |
| **Virtue trend forecaster**    | Projected standing trajectory                   | Simple time-series          | v3     |

**Why gradient boosting first, not deep learning:** the data is tabular,
per-user, and small. XGBoost dominates deep nets on small tabular data, trains in
seconds, and — decisively — is _interpretable_. Forge must be able to explain
"this looked hard because your last three evening quests slipped."
PyTorch stays in the stack for sequence models later, when data volume justifies it.

## Features

All features derive from **domain events** ([EVENTS](./EVENTS.md)) — the same
append-only record the rest of the product uses. There is no separate tracking
pipeline, so features can never disagree with the domain.

Feature families:

- **Quest attributes** — type, declared difficulty, duration, virtue tags, skill.
- **User history** — completion rate by type/virtue/time-of-day, current streaks,
  recent abandonment.
- **Load** — active quests, committed difficulty, recent completion volume.
- **Temporal** — day of week, time of day, days since last activity.
- **Trajectory** — recent virtue deltas, XP velocity.

**Cold start** is the hard case: a new user has no history. Forge falls back to
heuristics and population priors, then blends toward the personal model as
evidence accumulates. The UI must never present a cold-start guess with false
confidence.

## Lifecycle

```mermaid
flowchart LR
    EV["Domain events"] --> FS["Feature extraction"]
    FS --> TR["Training job (offline, batched)"]
    TR --> REG["Model registry<br/>(versioned artifact + metrics)"]
    REG --> INF["Inference (via forge-ml port)"]
    INF --> APP["apps/api"]
    APP --> EV
```

- **Training is offline and batched** — nightly or on-demand, never in a request.
- **Models are versioned artifacts** with the metrics and feature schema that
  produced them. An unversioned model is an unexplainable model.
- **Inference is synchronous but bounded**; a failure degrades to the heuristic
  rather than failing the request. ML must never be a hard dependency of the
  core loop.
- **Per-user models** (with population priors) — Forge's whole premise is that
  difficulty is personal.

## Burnout & anomaly detection

The most product-critical model, because it is the one that protects the user
_from_ the system ([P4](./CORE_PRINCIPLES.md#p4--sustainable-pace-over-maximisation)).

Watched signals:

- Rising abandonment/expiry rate.
- Committed difficulty exceeding demonstrated capacity.
- Sharp drop in activity after a sustained high-intensity period.
- Streak-driven behaviour with falling completion quality.

On detection, Forge **reduces demand**: proposes restorative quests, suppresses
difficulty escalation, and softens streak pressure. It does not notify harder.

Deliberately conservative: a false positive costs an unnecessary rest suggestion;
a false negative costs a user who burns out and quits. The asymmetry is obvious,
and the threshold reflects it.

## Honesty & interpretability

- **Never present a prediction as fact.** "This may take longer than you expect"
  — not "this will take 3.2 hours."
- **Explainability required** for anything user-facing (feature importances at
  minimum).
- **No dark patterns.** Models optimise for the user's stated goals, never for
  engagement. A model that increased session count while virtue standings
  flatlined would be a _failed_ model.
- **Evaluate on outcome, not fit.** The question is whether users grow, not
  whether AUC improved.

## Open questions

1. Where does the training job run — in-process worker, or separate service?
2. Do we need a real feature store, or is on-demand extraction from events
   sufficient at single-user scale? (Currently: the latter.)
3. Can population priors be built without compromising
   [privacy](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default)?
   Federated or differentially-private aggregation may be required.
