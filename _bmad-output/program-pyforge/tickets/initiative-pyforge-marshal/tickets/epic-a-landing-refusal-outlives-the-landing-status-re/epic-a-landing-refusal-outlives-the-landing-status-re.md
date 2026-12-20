---
type: epic
title: "A landing refusal outlives the landing — status reports it superseded (spec-pyforge-marshal CAP-266)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-266, MARSHL-REQ-212]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing refusal outlives the landing — status reports it superseded (spec-pyforge-marshal MARSHL-CAP-266)

## Description

Minted 2026-09-27 from the station Dream's entry of the same name: the 2026-09-25..27 fleet pictures kept
`landing refused -- MRS-DISP-020` in ATTENTION for doctor 30.3 (PR #1585) and marshal 46.6 (PR #1597) after
both PRs had merged by another route, both refused head SHAs were ancestors of `origin/main`, and both keys
read `done` in their tracked ledgers (`DW-marshal-disp020-stale-refusal-2026-09-25`). A new epic because
Epic 53 — whose Story 53.2 review (I1) first surfaced landing findings in status — is `done` (a done key never
moves). **HARD boundaries:** the refusal is never deleted, rewritten or re-journaled — the journal stays the
process-fact authority and git the repository-fact authority (AD-5, AD-33), reported side by side; the
marker is set only on a positive, corroborated merge, so an unreadable `main` or policy keeps the refusal in
ATTENTION.

## Outcome

Minted 2026-09-27 from the station Dream's entry of the same name: the 2026-09-25..27 fleet pictures kept `landing refused -- MRS-DISP-020` in ATTENTION for doctor 30.3 (PR #1585) and marshal 46.6 (PR #1597) after both PRs had merged by another route, both refused head SHAs were ancestors of `origin/main`, and both keys read `done` in their tracked ledgers (`DW-marshal-disp020-stale-refusal-2026-09-25`).

## Requirements

- MARSHL-CAP-266: a landing refusal whose story has since landed is reported as superseded, never as work owed
- MARSHL-REQ-212 (FR-212): `marshal status` shall report a landing refusal whose story has since landed as superseded, keeping the newest dispatch run's findings verbatim ← MARSHL-CAP-266

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-266 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 56` (ledger key `epic-56`: done).
