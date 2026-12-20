---
type: epic
title: "Wave F — The DuckDB Singularity"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-5, ATLAS-REQ-11, ATLAS-REQ-14, ATLAS-REQ-16, ATLAS-CAP-11]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave F — The DuckDB Singularity

## Description

One engine, contracts that halt, the policy gate CI consumes.

## Outcome

One engine, contracts that halt, the policy gate CI consumes.

## Requirements

- ATLAS-REQ-5 (FR-5): DuckDB replaces SQLite and all fragmented compute proposals ← ATLAS-CAP-6
- ATLAS-REQ-11 (FR-10): Data-quality contracts halt bad data (pandera-first) ← ATLAS-CAP-11
- ATLAS-REQ-14 (FR-16): Dependency-hygiene scan node (deptry) ← ATLAS-CAP-13
- ATLAS-REQ-16 (FR-18): Unified CI policy gate ← ATLAS-CAP-13
- ATLAS-CAP-11: Atlas shall stop a run on a malformed upstream payload rather than let the payload land in the store quietly

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-5, ATLAS-REQ-11, ATLAS-REQ-14, ATLAS-REQ-16 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 7` (ledger key `epic-7`: done).
