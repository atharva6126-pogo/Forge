# XP & Progression System

> **Status:** Living document · **Audience:** product + engineering · **See also:** [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md) · [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [DATABASE](./DATABASE.md) · [CORE_PRINCIPLES](./CORE_PRINCIPLES.md)

XP is Forge's economy. Get it wrong and the product becomes either meaningless
(inflation) or manipulative (a slot machine). This document is mostly about
_restraint_.

## What XP is for

XP exists to solve one problem: **the boring middle**. Real growth is slow and its
feedback is delayed by weeks. XP provides an honest, immediate signal that
progress happened — a bridge across the gap where motivation usually dies.

That framing sets the constraint: **XP must be a proxy for real progress, not a
substitute for it.** The moment users can earn XP without growing, the number is
worthless and so is the product.

## Sources

| Source            | Yields                    | Notes                       |
| ----------------- | ------------------------- | --------------------------- |
| Quest completion  | Primary XP, virtue-tagged | Scaled by difficulty        |
| Skill practice    | Modest XP + mastery       | Diminishing within a day    |
| Reflection ritual | Modest XP (Wisdom)        | Rewards honesty, not volume |
| Streak milestones | Small bonus               | Capped; see anti-inflation  |

**Not sources:** opening the app, browsing, connecting accounts, or any action
that isn't growth. This is [P3](./CORE_PRINCIPLES.md#p3--anti-gamification-integrity)
in practice.

## Virtue weighting

Every XP award is **tagged with the virtue it served**:

```
award(amount=40, virtue=COURAGE, source_event=QuestCompleted#…)
```

This single decision is what makes the reflection layer possible. Untagged XP
would only answer "how much did I do?"; tagged XP answers **"who am I becoming?"** —
which is the actual product question. It lets Forge say _"your Courage XP tripled
this quarter while Temperance flatlined"_, which is a genuinely useful sentence.

Awards are appended to the **`xp_ledger`** — append-only, one row per award,
referencing the source event id. Total XP is a `SUM`, never a mutable counter.
Consequences:

- Every level is auditable back to the acts that earned it.
- Idempotency is enforceable (`source_event_id` is unique), so at-least-once
  event delivery can't double-award ([EVENTS](./EVENTS.md#delivery--reliability)).
- **XP is never removed.** Sins dampen virtue _standing_; they never claw back
  earned XP ([VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md#the-sin-framing-a-deliberate-tension)).

### XP vs. virtue standing — two different questions

|           | XP                         | Virtue standing   |
| --------- | -------------------------- | ----------------- |
| Question  | "What have I done?"        | "Who am I now?"   |
| Direction | Monotonic, never decreases | Rises and decays  |
| Storage   | Append-only ledger         | Current-state row |

Both are needed. XP alone becomes a trophy cabinet; standing alone erases effort.

## The curve

`Progression.level_for(total_xp)` maps cumulative XP to a `Level`. It is a pure,
deterministic domain service — same input, same output, no clock, no randomness.

**Shape:** superlinear, so each level costs more than the last.

```
xp_required(level) = B · level^E
```

with `B` (base) and `E` (exponent, ~1.5) to be fixed during balancing.

Why superlinear:

- **Early levels should come fast.** The first week must feel like it's working,
  or the user never reaches the compounding part.
- **Later levels should be rare.** A level should mean something at level 40, and
  linear curves make late progress feel weightless.
- **It self-limits inflation.** Even generous per-quest XP can't trivially rocket
  a user up the curve.

**Deliberately excluded:** prestige/rebirth mechanics, XP multipliers, and
loot-box randomness. All three optimise for engagement rather than growth.

Concrete constants are an [open question](./PRODUCT_SPECIFICATION.md#open-product-questions)
resolved during balancing ([MILESTONES](./MILESTONES.md)).

## Anti-inflation

Five mechanisms keep XP honest over a five-year lifespan:

1. **Difficulty scaling** — trivial quests yield trivial XP. Difficulty is
   personal and ML-calibrated ([QUEST_SYSTEM](./QUEST_SYSTEM.md#difficulty--load)).
2. **Diminishing returns** — repeating the same quest for the same virtue yields
   progressively less; the tenth identical rep isn't worth the first.
3. **Daily soft cap** — beyond a per-day threshold, XP yield tapers. This
   protects against grinding and supports
   [sustainable pace](./CORE_PRINCIPLES.md#p4--sustainable-pace-over-maximisation).
4. **Capped streak bonuses** — streaks give a small, bounded bonus. Uncapped
   streaks create anxiety about rest, which is the opposite of the goal.
5. **No retroactive edits** — rewards are computed at completion from declared
   tags, and never revised.

**The self-report problem.** Forge largely trusts the user's word that a quest was
completed, so XP can always be "cheated". We consider this a non-issue: the user
is the only audience, there is no leaderboard to win, and cheating merely corrupts
their own mirror. Designing anti-cheat surveillance would violate
[P6](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default) and
[P7](./CORE_PRINCIPLES.md#p7--the-user-is-the-agent-the-ai-is-the-assistant) for
no benefit. **Honesty is a feature the user opts into, not a rule we enforce.**

## Levels & Growth

- **Level** — a milestone derived from total XP. Crossing one records
  `CharacterLevelledUp`. Levels are celebratory punctuation, not the point.
- **Growth** — a _trajectory_ over a period: virtue deltas, skill movement, and
  XP composition. This is what the reflection surface shows, because a trend is
  honest in a way a cumulative number never is.

A rising level with flat virtue standings is a real and important state — it means
the user is busy but not changing. Forge should say so.

## Open questions

1. Final `B` and `E` constants, and the daily cap threshold.
2. Should levels be global, or per-virtue (a "Courage level")? Per-virtue is
   richer but multiplies UI and balancing complexity.
3. Should XP decay ever? Current answer: **no** — decay belongs to standing, and
   mixing the two would blur two clean, distinct questions.
