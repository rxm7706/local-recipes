---
type: epic
title: "The semantic store has its upload times and archived flag (spec-pyforge-atlas CAP-69, FR-77)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-69]
sources: []
companions: []
after: []
status: done
risk: low
---

# The semantic store has its upload times and archived flag (spec-pyforge-atlas ATLAS-CAP-69, FR-77)

## Description

Minted 2026-10-24 from the Dream entry of that date, closing DW-atlas-37-6-2 and DW-atlas-37-7-2. Story 37.6 streams
every conda-forge version's upload times out of the full repodata; `semantic_packages` still declares its upload
inputs NULL and reads the archived flag only from the GitHub query a public run leaves empty, so the adoption-stage,
staleness and find-alternative boards read "unknown" or fresh. **HARD boundaries:** no core output changes; the
boards' dimension names stay; the version-downloads path moves behind `pyforge.atlas.board_projections`.

## Outcome

Minted 2026-10-24 from the Dream entry of that date, closing DW-atlas-37-6-2 and DW-atlas-37-7-2.

## Requirements

- ATLAS-CAP-69: the Vizro boards read the datasets the pipelines write

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-69 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).
