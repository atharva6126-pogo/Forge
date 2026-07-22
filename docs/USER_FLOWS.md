# User Flows

> **Status:** Living document · **Audience:** product + engineering + design · **See also:** [PRODUCT_SPECIFICATION](./PRODUCT_SPECIFICATION.md) · [QUEST_SYSTEM](./QUEST_SYSTEM.md) · [MEMORY_SYSTEM](./MEMORY_SYSTEM.md) · [.claude/ux.md](../.claude/ux.md)

The journeys that matter. These describe _behaviour and intent_, not screens —
interaction design is downstream of this.

---

## 1. Onboarding — declaring an identity

The highest-stakes flow in the product. If identity is vague, everything
downstream is noise ([P1](./CORE_PRINCIPLES.md#p1--identity-is-the-root)).

```mermaid
flowchart TD
    A["Welcome — what Forge is (and isn't)"] --> B["Guided identity conversation<br/>(AI-assisted)"]
    B --> C["Draft: identity statement + core values"]
    C --> D{"User refines"}
    D -->|edit| C
    D -->|accept| E["Character created"]
    E --> F["Seed virtues from identity"]
    F --> G["First 3 quests proposed (DRAFT)"]
    G --> H["User accepts at least one"]
    H --> I["Daily dashboard"]
```

**Design intent**

- **Conversation, not a form.** Most people cannot fill in "who I want to become"
  cold. The AI interviews, reflects back, and drafts — the user edits.
- **The user must edit or explicitly accept.** An AI-authored identity the user
  merely tapped past has no motivational force.
- **Small first commitment.** Exactly one accepted quest to finish onboarding.
  Asking for a grand plan on day one guarantees over-commitment
  ([P4](./CORE_PRINCIPLES.md#p4--sustainable-pace-over-maximisation)).
- **Honest framing up front** — Forge is not a therapist, and progress is slow.
  Setting expectations here prevents disappointment later.

**Success:** the user can state, in their own words, who they're becoming — and
their first quests visibly ladder up to it.

---

## 2. The daily loop

The flow that must feel effortless, because it runs every day.

```mermaid
flowchart LR
    A["Open dashboard"] --> B["See today: active quests + standing"]
    B --> C{"Act"}
    C -->|"complete"| D["One-tap complete"]
    C -->|"log"| E["Quick log / note"]
    C -->|"nothing today"| F["No penalty, no nag"]
    D --> G["Rewards: XP · virtues · skills"]
    G --> H["Memory written"]
    E --> H
    H --> I["Tomorrow's proposals adapt"]
```

**Design intent**

- **Completion is one tap.** Friction here kills the loop.
- **A quiet day is a legitimate state.** No guilt copy, no red badges. This is
  [P3](./CORE_PRINCIPLES.md#p3--anti-gamification-integrity) and
  [P5](./CORE_PRINCIPLES.md#p5--compassion-not-judgment) made concrete.
- **Rewards are explained.** Tapping an XP award shows which virtue it served and
  why — required by [honest measurement](./CORE_PRINCIPLES.md#p2--honest-measurement).
- **The loop closes.** What happened today shapes what is proposed tomorrow;
  otherwise the system is just a checklist.

---

## 3. Quest lifecycle (from the user's side)

```mermaid
sequenceDiagram
    participant AI as AI generator
    participant U as User
    participant Q as Quest
    participant P as Progression

    AI->>U: proposes DRAFT quests (identity + gaps + memory)
    U->>Q: accept / edit / reject
    Note over U,Q: rejection is signal, not failure
    Q->>Q: ACTIVE
    U->>Q: complete | abandon | (window elapses)
    Q->>P: QuestCompleted → XP, virtues, skills
    P->>U: growth reflected back
```

Abandonment prompts a **single, non-judgmental question** — was it the wrong
quest, the wrong time, or avoidance? The answer is the most valuable signal in
the system for both the coach and the difficulty model, and it is only obtainable
if the user doesn't feel judged for giving it.

---

## 4. Reflection ritual (weekly)

Where Forge earns its keep. Not a report — a conversation with evidence.

```mermaid
flowchart TD
    A["Trigger (weekly, or user-initiated)"] --> B["System assembles the period<br/>events · virtue deltas · XP composition · abandonments"]
    B --> C["AI synthesises an honest narrative"]
    C --> D["Present: what moved, what didn't, what to notice"]
    D --> E{"User responds"}
    E -->|"confirm a pattern"| F["Promote to semantic memory"]
    E -->|"reject"| G["Discard — user's view wins"]
    E -->|"identity feels wrong"| H["Redefine identity"]
    F --> I["Next period's quests adapt"]
    H --> I
```

**Design intent**

- **Stagnation is reported.** "Your Courage XP tripled; Temperance flatlined" is
  the sentence the product exists to deliver.
- **The user adjudicates patterns.** The AI proposes semantic memories; the user
  confirms. Never silent assertion ([MEMORY_SYSTEM](./MEMORY_SYSTEM.md#consolidation--forgetting)).
- **Identity can change here.** This is the only place it _should_ change — a
  deliberate ritual, not an idle edit.

---

## 5. Level-up

A brief, honest moment of punctuation — **not** a confetti-driven engagement
hook.

```mermaid
flowchart LR
    A["XP crosses threshold"] --> B["CharacterLevelledUp"]
    B --> C["Show what earned it<br/>(virtue composition of the level)"]
    C --> D["Return to the loop"]
```

Showing the _composition_ ("this level was 60% Discipline") turns a vanity moment
into information. See [XP_SYSTEM](./XP_SYSTEM.md#levels--growth).

---

## 6. Course-correction (system-initiated)

The flow that protects the user from the product.

```mermaid
flowchart TD
    A["ML detects rising load / abandonment / post-intensity drop"] --> B{"Confidence"}
    B -->|low| C["Do nothing"]
    B -->|high| D["Coach opens gently:<br/>'Last two weeks look heavy — want to lighten?'"]
    D --> E{"User"}
    E -->|yes| F["Propose restorative quests<br/>suppress difficulty escalation"]
    E -->|no| G["Respect it; keep watching"]
```

Forge **reduces demand** rather than increasing pressure — the opposite of what an
engagement-optimised product would do. See
[ML_ARCHITECTURE](./ML_ARCHITECTURE.md#burnout--anomaly-detection). The user can
always decline; [P7](./CORE_PRINCIPLES.md#p7--the-user-is-the-agent-the-ai-is-the-assistant).

---

## 7. Data export & deletion

A first-class flow, not a settings-page afterthought
([P6](./CORE_PRINCIPLES.md#p6--user-data-sovereignty--privacy-by-default)).

- **Export** — everything, in a portable format: identity history, quests, XP
  ledger, memories, reflections.
- **Delete** — real deletion, clearly explained, with the irreversible parts
  named honestly.
- **Private memories** — per-item exclusion from all AI context.

---

## Flows deliberately not built

- Social sharing / comparison — see [non-goals](./PRODUCT_SPECIFICATION.md#explicit-non-goals).
- Streak-rescue purchases or any monetised loss-aversion mechanic.
- Push-notification re-engagement campaigns unrelated to the user's own goals.
