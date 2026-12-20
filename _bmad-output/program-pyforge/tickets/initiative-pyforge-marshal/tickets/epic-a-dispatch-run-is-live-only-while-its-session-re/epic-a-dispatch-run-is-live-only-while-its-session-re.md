---
type: epic
title: "A dispatch run is live only while its session really runs in its worktree"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-160]
sources: []
companions: []
after: []
status: done
risk: low
---

# A dispatch run is live only while its session really runs in its worktree

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (a dead run read as live), on the operator's ruling
"yes mint both stories", and reshaped on 2026-10-11 by the rulings "Revert 90.1 now (Recommended)" and "Retitle
(Recommended)". Each story fixes one defect of shipped behaviour under the capability that shipped it, so no CAP is
minted and no flag is added. It is a new epic because the behaviour it fixes spans Epics 22, 83 and 90, which are all
`done`; Epic 90's key never moves, and Story 90.1's code was reverted, so Story 92.1 lands its behaviour again.
**HARD boundaries:** completion stays judged from git and process facts observed from outside, never from the
session's own report (AD-75, AD-9); liveness only observes processes, never signals them; a group read error is never
counted as a live session; marshal reports a stale run and never moves, deletes or rewrites a run dir; verification,
the fix turn and Story 89.1's gate do not change; the story lands only after an independent review (Story 83.18's
hold).

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (a dead run read as live), on the operator's ruling "yes mint both stories", and reshaped on 2026-10-11 by the rulings "Revert 90.1 now (Recommended)" and "Retitle (Recommended)".

## Requirements

- MARSHL-CAP-160: completion is judged from git and process facts, never self-reports

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-160 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 92` (ledger key `epic-92`: done).
