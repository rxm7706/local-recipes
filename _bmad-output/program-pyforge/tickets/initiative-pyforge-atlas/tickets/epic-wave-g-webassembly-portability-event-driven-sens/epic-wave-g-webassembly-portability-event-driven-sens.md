---
type: epic
title: "Wave G — WebAssembly Portability & Event-Driven Sensors"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-6, ATLAS-REQ-17, ATLAS-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave G — WebAssembly Portability & Event-Driven Sensors

## Description

Zero-backend read surface + event-driven ingestion. Sensor event sources and
the daemon revisit (Q2 tension) resolve at G3.

## Outcome

Zero-backend read surface + event-driven ingestion.

## Requirements

- ATLAS-REQ-6 (FR-6): Dagster orchestrates schedules + retries via `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- ATLAS-REQ-17 (FR-14): WASM portability for the intelligence surface ← ATLAS-CAP-16
- ATLAS-CAP-5: Atlas shall let upstream release activity pull the pipeline forward incrementally instead of waiting for the next scheduled tick

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-6, ATLAS-REQ-17 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 8` (ledger key `epic-8`: done).
