---
type: epic
title: "Every pre-rule atlas runtime capability sits behind a kill switch (2 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-9, ATLAS-CAP-13, ATLAS-CAP-20]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every pre-rule atlas runtime capability sits behind a kill switch (2 flags, one per CAP; the Guild flag rule's retrofit capability, Q6)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the ATLAS-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code). Three shapes: a verb switch, an invariant switch (the dependent verb refuses, the defect never reopens; ruling R3) and a behaviour switch (the pre-rule behaviour at one read site). Each key carries its clock from 2026-10-26; Story 42.4 (backlog) retires them on 2027-01-24 (Q4; ruling R5). Rows: `spec-pyforge-atlas` ATLAS-CAP-9, ATLAS-CAP-13, ATLAS-CAP-20.
**HARD boundaries:**
- Keys are read only through `pyforge.core.flags` or `django_pyforge.flags`, spelled literally; one tree, no second reader.
- No station exit code changes: a refusal is the usage code 2.
- No done story spec is rewritten; the inventory is regenerated.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's approval of the ATLAS-CAP-7 retrofit sheet (R1–R8): every capability the flag inventory reads as reachable at runtime and minted before the rule date sits behind one flag that defaults ON in every environment, a kill switch (spec-feature-flag-governance FTFLAG-CAP-7; Q6 one flag per CAP; Q3 a flag-off verb stays listed and refuses with the usage code).

## Requirements

- ATLAS-CAP-9: Atlas shall let an authoring or execution agent run a named pipeline and read its dataset without a load-bearing plugin
- ATLAS-CAP-13: Atlas shall give CI one schema-validated artifact and one exit code, so CI never scrapes CLI text
- ATLAS-CAP-20: The Workspace shall give a developer one command that executes every check CI executes, with pre-commit mirroring a subset (retired, never built)

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-9, ATLAS-CAP-13, ATLAS-CAP-20 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 42` (ledger key `epic-42`: in-progress).
