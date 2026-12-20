---
type: epic
title: "FR-15, FR-61 and FR-63 name what realizes them (spec-pyforge-atlas CAP-70, CAP-71)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-70, ATLAS-CAP-71]
sources: []
companions: []
after: []
status: done
risk: low
---

# FR-15, FR-61 and FR-63 name what realizes them (spec-pyforge-atlas ATLAS-CAP-70, ATLAS-CAP-71)

## Description

Minted 2026-10-25 from the station Dream's entry of the same date (FR-15, FR-61 and FR-63 had no capability to name), at
the operator's rulings on `DW-atlas-39-1`, "Restore 2 atlas CAPs (Recommended)" and "Cite the constraint
(Recommended)". Story 39.1 left the three on the fold's counted arrows. A chore under `spec-one-chain-per-station`
ATLAS-CAP-5 and ATLAS-CAP-3 that restores two shipped capabilities; no flag is added. It is a new epic because Epic 39 is done.
**HARD boundaries:**
- `SPEC.md` changes only by the render of ATLAS-CAP-70 and ATLAS-CAP-71 from the memlog decision.
- Only the three FR arrows move; no FR title, body or number moves. The satellite FR series is untouched.
- No detector rule change.

## Outcome

Minted 2026-10-25 from the station Dream's entry of the same date (FR-15, FR-61 and FR-63 had no capability to name), at the operator's rulings on `DW-atlas-39-1`, "Restore 2 atlas CAPs (Recommended)" and "Cite the constraint (Recommended)".

## Requirements

- ATLAS-CAP-70: kedro-skills guidance is adopted only after an audit against the architecture invariants
- ATLAS-CAP-71: the vscode-kedro adopt-or-defer decision is recorded

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-70, ATLAS-CAP-71 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 40` (ledger key `epic-40`: done).
- Validated 2026-12-17 (the chain-currency sweep, arch -> epics) against the architecture of that day, which moves no AD: ATLAS-CAP-70 now names `.agents/skills/` as the place passing guidance is committed (the lead session's decision of 2026-12-12), and the PRD's FR-61 consequence was restated to match. The requirement lines of this epic and its one Story hold as written. `tickets.py status` on `initiative-pyforge-atlas` exits 0 (182 tickets, 176 done).
