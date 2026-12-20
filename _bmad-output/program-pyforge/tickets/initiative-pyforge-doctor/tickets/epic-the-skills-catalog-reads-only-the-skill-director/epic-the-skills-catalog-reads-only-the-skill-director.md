---
type: epic
title: "The skills catalog reads only the skill directories git keeps (spec-pyforge-doctor CAP-84)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-84]
sources: []
companions: []
after: []
status: done
risk: low
---

# The skills catalog reads only the skill directories git keeps (spec-pyforge-doctor DOCTOR-CAP-84)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "the skills catalog reads only the skill directories git keeps", on the operator ruling of 2026-09-29 (a fix to repo tooling that no Story carries mints its own Story under the Spec that owns the tool). Landing marshal Story 137.1 (PR #2466), a full `pr-preflight` failed only on `docs-currency-generated-stale` for `docs/reference/skills-catalog.md`: the hook-deployed, gitignored `.claude/skills/caveman/` rendered a 134th skill against the 133 on `main`, while CI's checkout, which has no such directory, stays green. Epic 78 is not skipped: the harness-parity Phase 3 branch (`harness-parity-phase3`, not yet merged) mints it. Noted 2026-12-07: after the estate's move to BMAD v7 every skill is a real folder under `.agents/skills/` and `.claude/skills/` holds only links (operator ruling 2026-12-07 (bd): 'One real tree for everything'), so the generator then lists the directories git keeps under the real tree; Story 83.14 moves it, and Story 79.1 stands as landed.

**HARD boundaries:**
- The page's columns, order and categories, the generator's `--check` exit codes (0 current, 1 stale) and its `--root` option do not move; no other generator changes.
- No flag (`spec-feature-flag-governance` Q1, a fix); no capability text moves; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "the skills catalog reads only the skill directories git keeps", on the operator ruling of 2026-09-29 (a fix to repo tooling that no Story carries mints its own Story under the Spec that owns the tool).

## Requirements

- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-84 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 79` (ledger key `epic-79`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 79.1 waits on Story 30.3, so this Epic waits on Epic 30 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
