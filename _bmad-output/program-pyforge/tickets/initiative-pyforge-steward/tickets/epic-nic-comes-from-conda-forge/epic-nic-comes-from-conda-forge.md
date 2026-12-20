---
type: epic
title: "nic comes from conda-forge (spec-pyforge-steward CAP-176)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-176]
sources: []
companions: []
after: []
status: done
risk: low
---

# nic comes from conda-forge (spec-pyforge-steward STEWRD-CAP-176)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's rulings of 2026-11-28: "nic is available on conda-forge now", then "Do this task here".
**Amended 2026-11-28:** after review round 1, on the operator's ruling "Widen to all platforms" (the feedstock published linux-aarch64, osx-arm64 and win-arm64 builds the same day), `nic` moves from the linux-64 target table into the feature's own dependencies, and `recipes/nebari-infrastructure-core` is re-mirrored to the feedstock.
**HARD boundaries:**
- `nebari-infrastructure-core` sits in `[feature.pyforge-steward.dependencies]`, so every platform the feature solves carries it; no lock record other than its own moves, and the workspace channel list stays while other dependencies need SelfExplainML.
- No flag (chore).

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's rulings of 2026-11-28: "nic is available on conda-forge now", then "Do this task here".

## Requirements

- STEWRD-CAP-176: an NKP cluster is brought up, torn down and reported from one tracked config through `steward deploy nic`

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-176 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 151` (ledger key `epic-151`: done).
