---
type: epic
title: "Every pre-rule scribe runtime capability sits behind a kill switch (1 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-32]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every pre-rule scribe runtime capability sits behind a kill switch (1 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the SCRIBE-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code). Three shapes: a verb switch, an invariant switch (the dependent verb refuses, the defect never reopens; ruling R3) and a behaviour switch (the pre-rule behaviour at one read site). Each key carries its clock from 2026-10-26; Story 29.2 (backlog) retires them on 2027-01-24 (Q4; ruling R5). Rows: `spec-pyforge-scribe` SCRIBE-CAP-32.
**HARD boundaries:**
- Keys are read only through `pyforge.core.flags` or `django_pyforge.flags`, spelled literally; one tree, no second reader.
- No station exit code changes: a refusal is the usage code 2.
- No done story spec is rewritten; the inventory is regenerated.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the SCRIBE-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code).

## Requirements

- SCRIBE-CAP-32: this Epic shall give every session one derived picture of the BMAD estate

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-32 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: in-progress).
