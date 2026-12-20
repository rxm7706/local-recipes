---
type: epic
title: "A killed test run leaves no stand-in server behind (spec-pyforge-steward CAP-175)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# A killed test run leaves no stand-in server behind (spec-pyforge-steward STEWRD-CAP-175)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "Yes, fix it here".
**HARD boundaries:**
- No test signals a process it did not start; another session's stand-ins are never swept.
- `scripts/platform-ci-local.sh` and the real services it starts do not change.

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "Yes, fix it here".

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 129` (ledger key `epic-129`: done).
