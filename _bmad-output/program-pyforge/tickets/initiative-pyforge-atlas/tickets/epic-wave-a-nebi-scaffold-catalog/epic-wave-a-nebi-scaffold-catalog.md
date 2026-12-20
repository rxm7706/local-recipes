---
type: epic
title: "Wave A — `nebi` Scaffold & Catalog"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-1, ATLAS-REQ-3, ATLAS-REQ-4, ATLAS-REQ-18, ATLAS-CAP-2, ATLAS-CAP-3]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave A — `nebi` Scaffold & Catalog

## Description

Build the harness: scaffold, catalog, incremental dataset class — and the
first two verify gates the loop needs before it may run anything.

## Outcome

Build the harness: scaffold, catalog, incremental dataset class — and the first two verify gates the loop needs before it may run anything.

## Requirements

- ATLAS-REQ-1 (FR-1): Declarative data access via the Kedro Data Catalog ← ATLAS-CAP-2
- ATLAS-REQ-3 (FR-3): `IncrementalParquetDataset` preserves TTL gating ← ATLAS-CAP-3
- ATLAS-REQ-4 (FR-4): `phase_state` removed; resumability via runner + persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7
- ATLAS-REQ-18 (FR-15): Pixi-first, nebi-scaffolded, conda-forge-only ← ATLAS-CAP-72
- ATLAS-CAP-2: Atlas shall keep data-access logic out of node functions and send each credential only to the host it belongs to
- ATLAS-CAP-3: Atlas shall make freshness, resumption and re-fetch decisions in one reusable dataset class, never in a node

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-1, ATLAS-REQ-3, ATLAS-REQ-4, ATLAS-REQ-18 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 2` (ledger key `epic-2`: done).
