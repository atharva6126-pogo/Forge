# Skill System

> **Status:** Living document · **Audience:** product + engineering · **See also:** [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [XP_SYSTEM](./XP_SYSTEM.md) · [VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md) · [DOMAINS](./DOMAINS.md)

Virtues describe _who you are_. Skills describe _what you can do_. Forge tracks
both because a person's growth is not reducible to either alone.

## Skills vs. virtues

|          | Skill                                              | Virtue                         |
| -------- | -------------------------------------------------- | ------------------------------ |
| Question | "What can I do?"                                   | "Who am I?"                    |
| Scope    | Specific, nameable (Spanish, SQL, public speaking) | General disposition            |
| Origin   | User-defined, open set                             | Fixed taxonomy of six          |
| Measure  | Mastery `0..100`, per skill                        | Standing `0..100`, per virtue  |
| Decay    | Faster — skills rust quickly                       | Slower — character is stickier |

Both decay, but at different rates, and that asymmetry is intentional: three
months without Spanish costs you real Spanish; three months without a courageous
act does not make you a coward.

**Why the skill set is open while virtues are closed:** skills are the user's own
domain — nobody can enumerate every competence a person might pursue, and a
closed list would be useless. Virtues are the _evaluative frame_, and a
user-editable frame can't evaluate anything ([VIRTUE_SYSTEM](./VIRTUE_SYSTEM.md#the-taxonomy)).

## Model

`Skill` is its own **aggregate root** with a separate per-character
`skill_progress` record. Two reasons: the same skill definition ("Spanish") is
shared across users in the SaaS phase, and skill practice changes on a completely
different cadence from Character updates — merging them would create wide,
contended transactions ([DOMAINS](./DOMAINS.md#why-these-boundaries)).

### Mastery

`mastery ∈ 0..100`, interpreted in bands rather than as a precise score
(precision here would be false confidence):

| Band   | Meaning                                      |
| ------ | -------------------------------------------- |
| 0–20   | Novice — exposure, needs scaffolding         |
| 21–40  | Advanced beginner — can work with reference  |
| 41–60  | Competent — independent on routine work      |
| 61–80  | Proficient — handles novelty, teaches basics |
| 81–100 | Expert — intuitive, extends the field        |

### Growth curve

Mastery gain is **logarithmic**: early practice moves the needle fast, later
practice barely at all. This mirrors real skill acquisition, and it prevents the
dishonest pattern where grinding easy reps yields "expert" status.

```mermaid
flowchart LR
    P["Practice<br/>(quest completion / logged session)"] --> G["Mastery gain<br/>× diminishing by current level<br/>× quest difficulty"]
    G --> M["Mastery 0..100"]
    T["Time without practice"] --> D["Decay"]
    D --> M
```

### Decay

Mastery decays after a **grace period** of inactivity, and decays _faster at
higher mastery_ — maintaining expertise costs more than maintaining familiarity.
Decay has a **floor** proportional to peak mastery: you never return to zero in
something you once knew well, because that is not how humans work and pretending
otherwise would be demoralising and false.

## Skill trees

Skills may declare **prerequisites**, forming a DAG:

```mermaid
flowchart TD
    F["Fundamentals of programming"] --> P["Python"]
    F --> SQL["SQL"]
    P --> DS["Data structures"]
    P --> ML["Applied ML"]
    SQL --> ML
    DS --> ML
```

Prerequisites are **advisory, not locking**. Forge warns that Applied ML usually
wants Python first; it does not forbid the attempt. Hard gates would be
paternalistic and often wrong ([P7 — the user is the agent](./CORE_PRINCIPLES.md#p7--the-user-is-the-agent-the-ai-is-the-assistant)).

Their real value is **quest generation**: the AI proposes the prerequisite when
the user's goal outruns their foundation.

## Interaction with the rest of the system

- **Quests advance skills.** A quest may attach a skill; completing it grants
  mastery scaled by difficulty ([QUEST_SYSTEM](./QUEST_SYSTEM.md#rewards)).
- **Skills yield XP**, but less than quests — practice is real progress, but
  quests are where commitment lives ([XP_SYSTEM](./XP_SYSTEM.md#sources)).
- **Skills usually carry virtue affinity.** Sustained learning is Wisdom;
  practising something you're bad at in public is Courage.
- **The AI uses skill gaps** plus Identity to propose learning quests
  ([AI_ARCHITECTURE](./AI_ARCHITECTURE.md)).

## Open questions

1. Should mastery be self-assessed, evidence-derived, or both? Self-assessment is
   honest-ish and cheap; evidence is rigorous but hard to collect.
2. Should there be a shared skill catalogue across users (enabling better quest
   templates), or is a purely personal set simpler and more private?
3. Does spaced repetition deserve first-class modelling for learning quests?
