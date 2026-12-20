---
type: epic
title: "The platform suite runs on a macOS laptop (spec-pyforge-steward CAP-175, CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# The platform suite runs on a macOS laptop (spec-pyforge-steward STEWRD-CAP-175, STEWRD-CAP-5)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "why - The platform suite and its mypy step, which can't run on this Mac, cant we fix this".
**HARD boundaries:**
- No pin of another environment moves; the lock change is additions only, and `git` stays at the version every other environment locks.
- The station CLI never inherits a caller's `PATH`.
- No assertion that holds on Linux is weakened.

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "why - The platform suite and its mypy step, which can't run on this Mac, cant we fix this".

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 128` (ledger key `epic-128`: done).
