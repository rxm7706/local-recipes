---
type: epic
title: "Wave B — Pipeline Node Porting & MCP Integration"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-2, ATLAS-REQ-4, ATLAS-REQ-6, ATLAS-REQ-7, ATLAS-REQ-13, ATLAS-REQ-15, ATLAS-REQ-19, ATLAS-REQ-20, ATLAS-REQ-21, ATLAS-CAP-14, ATLAS-CAP-15]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave B — Pipeline Node Porting & MCP Integration

## Description

Port every phase, prove parity, expose the MCP surface, land the three new
signals. Wave-B verify assets are TEA `atdd` red-phase fixtures; the
`parity-diff` harness is built incrementally through B1–B3 and consumed at the
attended B4 event. B8/B9/B10 are additive, never parity-gated.

## Outcome

Port every phase, prove parity, expose the MCP surface, land the three new signals.

## Requirements

- ATLAS-REQ-2 (FR-2): Phases refactored into modular, DAG-resolved pipelines ← ATLAS-CAP-1
- ATLAS-REQ-4 (FR-4): `phase_state` removed; resumability via runner + persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7
- ATLAS-REQ-6 (FR-6): Dagster orchestrates schedules + retries via `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- ATLAS-REQ-7 (FR-7): MCP surface preserved (Kedro-API-native; kedro-mcp never load-bearing) ← ATLAS-CAP-9
- ATLAS-REQ-13 (FR-13): Universal SBOM ingestion normalized to CycloneDX ← ATLAS-CAP-13
- ATLAS-REQ-15 (FR-17): Transitive resolution + the universe BOM extend the intake ← ATLAS-CAP-13, ATLAS-CAP-15
- ATLAS-REQ-19 (FR-19): Conda-native vulnerability source — Basilisk (prefix.dev) ← ATLAS-CAP-14
- ATLAS-REQ-20 (FR-20): Release-to-availability velocity signal (rebuild-cadence-guarded) ← ATLAS-CAP-14
- ATLAS-REQ-21 (FR-21): Migration-readiness source — conda-forge-bot-data status datasets ← ATLAS-CAP-14
- ATLAS-CAP-15: Atlas shall run reports and exports as downstream nodes of the rebuild, so a consumer never reads an old one silently
- ATLAS-CAP-14: Atlas shall carry a newly ingested signal to the read surface without renegotiating parity scope or repeating a known measurement error

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-2, ATLAS-REQ-4, ATLAS-REQ-6, ATLAS-REQ-7, ATLAS-REQ-13, ATLAS-REQ-15, ATLAS-REQ-19, ATLAS-REQ-20, ATLAS-REQ-21 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 3` (ledger key `epic-3`: done).
