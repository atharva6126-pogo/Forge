<!--
  Title must follow Conventional Commits, e.g. `feat(quests): add quest expiry`.
  See docs/development/git-workflow.md.
-->

## Summary

<!-- What does this change and why? Link the issue it closes. -->

Closes #

## Type of change

- [ ] `feat` — new capability
- [ ] `fix` — bug fix
- [ ] `refactor` — no behaviour change
- [ ] `docs` — documentation only
- [ ] `chore` / `ci` / `build` — tooling

## Checklist

- [ ] Follows the layering rules in [`.claude/architecture.md`](../.claude/architecture.md) (dependencies point inward; `forge-domain` stays pure).
- [ ] `make lint`, `make type-check`, and `make test` pass locally.
- [ ] Tests added/updated for the change.
- [ ] Docs updated where behaviour or design changed; new significant decisions recorded as an ADR in `docs/adr/`.
- [ ] No secrets, keys, or real `.env` values committed.

## Notes for reviewers

<!-- Anything reviewers should focus on, trade-offs, follow-ups. -->
