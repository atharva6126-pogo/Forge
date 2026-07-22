# Virtue System

> **Status:** Living document · **Audience:** product + engineering · **See also:** [DOMAINS](./DOMAINS.md) · [XP_SYSTEM](./XP_SYSTEM.md) · [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [CORE_PRINCIPLES](./CORE_PRINCIPLES.md)

The virtue system is Forge's moral spine. It is what makes progression mean
something other than "you did more stuff."

## Why virtues at all

Most self-improvement tools measure **outputs** (tasks done, minutes logged).
Outputs are easy to count and easy to game, and they answer the wrong question.
Forge measures **character** — the dispositions a person is trying to build —
because that is what the user's [Identity](./DOMAINS.md#identity) is actually
about. A quest matters because of the virtue it exercises, not because it exists.

## The taxonomy

Six cultivated virtues, deliberately small and fixed:

| Virtue         | What it means in Forge              | Typical evidence                               |
| -------------- | ----------------------------------- | ---------------------------------------------- |
| **Wisdom**     | Learning, reflection, good judgment | Study quests, reflections, decision journaling |
| **Courage**    | Acting despite discomfort or fear   | Hard conversations, shipping, facing avoidance |
| **Temperance** | Moderation, restraint, rest         | Sleep, limits honoured, deliberate rest        |
| **Justice**    | Fairness and obligation to others   | Commitments kept, contributions, repair        |
| **Discipline** | Consistency without supervision     | Streaks of substance, showing up               |
| **Compassion** | Care for self and others            | Support given, self-kindness after failure     |

**Why fixed and small?** A user-defined taxonomy sounds flexible but destroys
comparability over time and makes the whole progression model unbalanceable —
if the user can invent "Productivity" and route everything to it, the system
becomes a mirror rather than a guide. Whether the set should be _partially_
configurable is an [open product question](./PRODUCT_SPECIFICATION.md#open-product-questions);
changing it requires an ADR.

### Counter-virtues (Sins)

Seven classical counter-virtues are modelled — Sloth, Gluttony, Wrath, Pride,
Envy, Greed, Lust — as `SinKind` with a `severity`.

## The sin framing: a deliberate tension

**This is the most ethically loaded decision in the product, so it is documented
rather than assumed.**

The problem: shame is a _terrible_ driver of behaviour change. Research on
self-compassion is fairly consistent — self-criticism predicts avoidance and
relapse, while self-compassion predicts recovery. A system that tells a user they
committed "Sloth" risks producing exactly the spiral Forge exists to break. It
also risks moralising in a way that is culturally presumptuous.

Why keep the language anyway: the classical vice vocabulary is _legible_ and
_memorable_. It gives a shared, non-clinical name to real patterns, and it pairs
naturally with the virtue framing that makes the product distinctive.

**The resolution — sins are friction patterns, never verdicts:**

1. **No shame mechanics.** No red screens, no guilt copy, no "you failed" states.
2. **Sins are observations the user confirms**, never AI-assigned judgments.
   Forge may notice a pattern and _ask_; it does not convict.
3. **Sins dampen, they do not punish.** They slow virtue growth (a modest
   negative contribution); they never subtract XP already earned. Taking XP away
   is punitive and would violate the append-only
   [XP ledger](./DATABASE.md#design-decisions-worth-defending).
4. **Every sin has a paired path forward** — the surface that names a pattern
   also proposes the quest that addresses it.
5. **Renaming is on the table.** If usage shows the language harms more than it
   clarifies, we rename it (`FrictionPattern`) via ADR. The _mechanic_ is sound;
   the _label_ is a hypothesis.

This directly implements [P5 — Compassion, not judgment](./CORE_PRINCIPLES.md#p5--compassion-not-judgment).

## Mechanics

### Standing

Each virtue has a **standing** in `0..100` — a bounded, slow-moving measure of how
strongly the user currently embodies it. Bounded because unbounded scores
inevitably become vanity numbers ([P3](./CORE_PRINCIPLES.md#p3--anti-gamification-integrity)).

### How standing changes

```mermaid
flowchart LR
    QC["QuestCompleted"] -->|"+ weighted by quest's virtue tags"| VS["Virtue standing"]
    QA["QuestAbandoned"] -->|"small negative signal"| VS
    SR["SinRecorded"] -->|"dampens"| VS
    T["Time passing"] -->|"decay toward baseline"| VS
```

Three forces, and the third is the important one:

- **Evidence raises standing.** Completing a quest tagged `Courage` raises
  Courage, scaled by the quest's difficulty.
- **Friction dampens it.** Abandonment and confirmed sins reduce upward pressure.
- **Decay pulls toward baseline.** Standing is a claim about _who you are now_.
  Virtue you stopped practising six months ago is not a virtue you still have.
  Decay is what stops the system becoming a trophy cabinet, and it is why
  standing can honestly be called a measure of character rather than history.

Decay is **gentle and asymmetric**: slower than growth, so a bad week does not
erase a good quarter. Exact rates are deferred to balancing
(see [MILESTONES](./MILESTONES.md)).

### Diminishing returns

Repeatedly farming the same easy quest for the same virtue yields progressively
less. This is the anti-gaming mechanism, and it mirrors reality: the tenth
identical rep builds less character than the first.

## Relationship to the rest of the system

- **Quests** carry virtue tags; completing them is the primary evidence source
  ([QUEST_SYSTEM](./QUEST_SYSTEM.md)).
- **XP** is virtue-weighted — the ledger records _which_ virtue each award served,
  which is what makes trajectory reporting possible ([XP_SYSTEM](./XP_SYSTEM.md)).
- **Growth** is computed from virtue trends over a period; it is the honest
  reflection output, not a leaderboard.
- **Identity** determines which virtues _matter most_ to this user; the AI weights
  quest proposals accordingly ([AI_ARCHITECTURE](./AI_ARCHITECTURE.md)).

## Open questions

1. Should users weight virtues by personal priority, or does that reintroduce the
   self-mirroring problem?
2. Should standing be visible as a number at all, or only as a trend? Numbers
   invite optimisation; trends invite reflection.
3. What is the right baseline for decay — a global default, or personal?
