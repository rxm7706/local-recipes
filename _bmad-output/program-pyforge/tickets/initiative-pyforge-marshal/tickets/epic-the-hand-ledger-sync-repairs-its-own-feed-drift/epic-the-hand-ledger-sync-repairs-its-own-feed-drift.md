---
type: epic
title: "The hand ledger sync repairs its own feed drift (spec-pyforge-marshal CAP-265)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-265, MARSHL-REQ-211]
sources: []
companions: []
after: []
status: done
risk: low
---

# The hand ledger sync repairs its own feed drift (spec-pyforge-marshal MARSHL-CAP-265)

## Description

Minted 2026-09-24 from the station Dream's entry of the same name: doctor 24.2 and 24.3 (PRs #1577/#1578,
#1579/#1580) each needed the identical manual `--repair-feed` + hand-promote + separate PR dance because
`sprint-ledger-sync`'s regression guard refused a promotion over unrelated stale feed keys (13 and 14,
respectively). A new epic because Epic 51 — the `dispatch_land_finalize` reliability thread it was filed
under — is `done` (a done key never moves).

**Re-scoped 2026-09-28 (operator ruling; MARSHL-CAP-265 amended; Story 54.1's key, epic and status kept).** The
2026-09-24 premise was a misread. The automatic promotions of 24.2 and 24.3 computed the promotion and died on
the pre-push push timeout (MARSHL-CAP-277, Story 68.1); `cli/land._promote_sprint_ledger` advances the landed key in the
tracked twin directly and only warns about feed drift. Feed drift blocked only the human fallback,
`sprint-ledger-sync` (`scripts/promote_sprint_status.py`), whose regression guard refuses a whole sync over keys
the operator is not promoting. **HARD boundaries:** the repair is exactly `--repair-feed`'s one-directional pull
of the tracked twin's values into the feed — never a key moved away from `done`, never a key the feed advances
rewritten; `--allow-regression` stays the one way out of `done`; the automated landing path is untouched.

## Outcome

Minted 2026-09-24 from the station Dream's entry of the same name: doctor 24.2 and 24.3 (PRs #1577/#1578, #1579/#1580) each needed the identical manual `--repair-feed` + hand-promote + separate PR dance because `sprint-ledger-sync`'s regression guard refused a promotion over unrelated stale feed keys (13 and 14, respectively).

## Requirements

- MARSHL-CAP-265: the hand ledger sync repairs unrelated feed drift itself and names every key it repaired
- MARSHL-REQ-211 (FR-211): The hand ledger sync shall repair unrelated feed drift itself ← MARSHL-CAP-265

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-265 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 54` (ledger key `epic-54`: done).
