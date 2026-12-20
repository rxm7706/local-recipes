---
type: epic
title: "The estate catalog reads only in-tree skills (spec-pyforge-scribe CAP-32)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-32]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate catalog reads only in-tree skills (spec-pyforge-scribe SCRIBE-CAP-32)

## Description

Minted 2026-09-30 from the station Dream's Realization log entry of the same date: a defect in
SCRIBE-CAP-32's realization, not a new capability, so no CAP is minted. A new epic because Epic 24 is
`done`. One story. **HARD boundaries:** the catalog's sources and sections do not change; the
rendered file on a clean checkout is byte-identical; no network call and no `pyforge.<station>`
import; the check's exit-code domain (0 / 1 / 2) is unchanged. (amended 2026-11-01: Story 25.2 added, a fix from the
EGM fleet audit, marshal Story 113.7.)

## Outcome

Minted 2026-09-30 from the station Dream's Realization log entry of the same date: a defect in SCRIBE-CAP-32's realization, not a new capability, so no CAP is minted.

## Requirements

- SCRIBE-CAP-32: every session reads one derived picture of the BMAD estate

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-32 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).
