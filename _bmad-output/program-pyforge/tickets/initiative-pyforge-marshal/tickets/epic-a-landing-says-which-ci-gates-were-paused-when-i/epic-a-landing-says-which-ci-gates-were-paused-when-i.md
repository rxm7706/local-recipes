---
type: epic
title: "A landing says which CI gates were paused when it merged (spec-pyforge-marshal CAP-292)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-292, MARSHL-REQ-239]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing says which CI gates were paused when it merged (spec-pyforge-marshal MARSHL-CAP-292)

## Description

Minted 2026-10-14 from the station Dream's entries of 2026-10-12 (ci pauses at merge) and 2026-10-14 (ci pauses at
merge, specced), at the operator's direction to mint the CI-pause stories once steward Story 99.3 landed; it merged
2026-10-13 (`7ec2ea85f3`). The plan's marshal row (`docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md` § 6)
named it Story 98.1; Epics 98 and 99 went to other work first. A new epic because MARSHL-CAP-292 is new behaviour.
**HARD boundaries:**
- The record changes no landing verdict and waits on no CI; an unreadable status is `unknown`, never an empty list.
- Steward is read only through `pyforge steward ci status --json`; marshal never imports `pyforge.steward` and never
  reads `gh`, the Actions API or the registry itself.
- Flagged (`pyforge.marshal.landing_ci_pauses`); off, a landing writes exactly what it writes today.

## Outcome

Minted 2026-10-14 from the station Dream's entries of 2026-10-12 (ci pauses at merge) and 2026-10-14 (ci pauses at merge, specced), at the operator's direction to mint the CI-pause stories once steward Story 99.3 landed; it merged 2026-10-13 (`7ec2ea85f3`).

## Requirements

- MARSHL-CAP-292: a dispatch landing records which CI surfaces were paused when it merged
- MARSHL-REQ-239 (FR-239): WHEN `pyforge.marshal.landing_ci_pauses` is on, the dispatch landing shall read `pyforge steward ci status --json` once and record the paused CI surfaces ← MARSHL-CAP-292

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-292 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 100` (ledger key `epic-100`: done).
