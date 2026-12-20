---
type: epic
title: "A challenge run past its ceiling is checked without a race (spec-pyforge-marshal:CAP-298)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-298, MARSHL-REQ-240]
sources: []
companions: []
after: []
status: done
risk: low
---

# A challenge run past its ceiling is checked without a race (spec-pyforge-marshal:MARSHL-CAP-298)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "fix the marshal flaky test too".
**HARD boundaries:**
- A session that outlives its ceiling still fails the test.
- The runner's code does not change; only the test's read of its fake session does.

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "fix the marshal flaky test too".

## Requirements

- MARSHL-CAP-298: `marshal factory challenge` runs a fresh-context review of one chain artifact
- MARSHL-REQ-240 (FR-240): `marshal factory challenge` shall run a fresh-context review of one chain artifact, for one stage of mint, decompose, readiness, drift or rules ← MARSHL-CAP-298

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-298 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 119` (ledger key `epic-119`: done).
