# UX principles

Journeys: [`docs/USER_FLOWS.md`](../docs/USER_FLOWS.md) ·
Product commitments: [`docs/CORE_PRINCIPLES.md`](../docs/CORE_PRINCIPLES.md) ·
Implementation: [frontend.md](./frontend.md)

## The feeling to aim for

**A calm, honest mirror.** Forge should feel like a thoughtful coach who
remembers you — not a game, not a productivity dashboard, not a notification
machine. If a screen feels like it's trying to _get_ something from the user, it's
wrong.

## Rules that follow from the principles

### Never manipulate

No artificial urgency, no loss-aversion framing, no streak-rescue offers, no dark
patterns. If a mechanic works by making the user anxious, it does not ship
([P3](../docs/CORE_PRINCIPLES.md#p3--anti-gamification-integrity)).

### A quiet day is a legitimate state

No red badges, no guilt copy, no "you broke your streak!" Empty states are calm
and inviting, never accusatory
([P5](../docs/CORE_PRINCIPLES.md#p5--compassion-not-judgment)).

### Always explain the number

Every XP award, level, and virtue movement must be traceable to what caused it.
Tapping a number shows why. Unexplainable numbers are vanity metrics
([P2](../docs/CORE_PRINCIPLES.md#p2--honest-measurement)).

### Show trajectory, not just totals

Trends answer "am I becoming who I said?"; cumulative totals only flatter. Prefer
a sparkline over a big number.

### The user decides

The AI proposes; the user accepts, edits, or rejects. Never auto-commit a quest,
never silently edit identity, and always offer a visible way to decline
([P7](../docs/CORE_PRINCIPLES.md#p7--the-user-is-the-agent-the-ai-is-the-assistant)).

### Reduce demand under strain

When load or abandonment rises, the interface offers _less_, not more. Suggest
rest; suppress escalation
([P4](../docs/CORE_PRINCIPLES.md#p4--sustainable-pace-over-maximisation)).

## Interaction standards

- **One-tap completion.** The daily loop must be effortless; friction here kills
  the product.
- **Progressive disclosure.** Surface today's action first; depth on demand.
- **Optimistic UI** for completion, with honest rollback on failure.
- **Loading:** skeletons over spinners for known layouts.
- **Errors:** plain language, a clear next step, never a raw error code.

## Visual language

- Semantic Tailwind tokens only — light and dark are both first-class.
- Restrained typography; generous whitespace. This is a reflective tool.
- Colour carries meaning (virtue identity, trend direction), never decoration
  alone — and never colour as the _only_ signal.
- Motion is short, purposeful, and respects `prefers-reduced-motion`.

## Accessibility (non-negotiable)

- Semantic HTML; correct roles and labels.
- Full keyboard operability with visible focus.
- WCAG AA contrast minimum.
- Announce dynamic updates to assistive tech.
- Never convey state by colour alone.

## Copy

- Second person, plain, warm, unsentimental.
- Honest about slowness — never promise transformation in a week.
- Name patterns without judgment: _"evening quests slip more often"_, not
  _"you keep failing at night"_.
- No hype, no exclamation-mark enthusiasm, no fake celebration.

## The test before you ship a screen

> If the user could see exactly how this works, would they still trust it?

If not, redesign it.
