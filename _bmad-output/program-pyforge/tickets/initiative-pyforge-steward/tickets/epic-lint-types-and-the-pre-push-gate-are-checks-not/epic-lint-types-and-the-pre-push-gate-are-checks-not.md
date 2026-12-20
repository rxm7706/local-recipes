---
type: epic
title: "Lint, types and the pre-push gate are checks, not prose (spec-pyforge-steward CAP-153..154)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153, STEWRD-CAP-154]
sources: []
companions: []
after: []
status: done
risk: low
---

# Lint, types and the pre-push gate are checks, not prose (spec-pyforge-steward STEWRD-CAP-153..154)

## Description

Minted 2026-09-20 (evening) from the Dream entry of the same name: two `TODO:` lines had stood in `AGENTS.md`'s managed
block since 2026-09-04 because they were prose, never a Story. Verified 2026-09-20: CI lints/types only `src/platform`;
the ten `pyforge-*` packages have no `[tool.ruff]` / `[tool.mypy]`, no task and no lane; the commit-message rule has
no hook; and PR #1551 went red the same day on a coverage floor `pr-preflight` would have caught locally.
**HARD boundaries:** `src/platform`'s `platform-ci` lane and its local twin are untouched; the CI lane and the
`pr-preflight` leg call the SAME pixi tasks (no second invocation to drift); the `pre-push` hook has one documented
opt-out env var and no silent skip; the block's two `TODO:` lines go only in the landing that makes them enforced.

## Outcome

Minted 2026-09-20 (evening) from the Dream entry of the same name: two `TODO:` lines had stood in `AGENTS.md`'s managed block since 2026-09-04 because they were prose, never a Story.

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
- STEWRD-CAP-154: the pre-commit set: attribution lines and un-preflighted pushes are refused by hooks, not prose

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153, STEWRD-CAP-154 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 66` (ledger key `epic-66`: done).
- Decision: 2026-12-19 (steward Story 166.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories of this Epic wait on Stories of Epic 68, so this Epic declares each wait in `after` in the initiative's `tickets.toml` and its table moves after theirs: the build order puts the Epics a Story waits on first. No id changes.
