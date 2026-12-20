---
type: epic
title: "Wave H — The AI Software Factory & Karpathy Wiki"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-6, ATLAS-REQ-22, ATLAS-CAP-17]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave H — The AI Software Factory & Karpathy Wiki

## Description

The factory layer consumes pipeline outputs and writes only wiki/CMS (AD-22).
MinIO server provisioning is an H1 precondition (Spine Deferred).

## Outcome

The factory layer consumes pipeline outputs and writes only wiki/CMS (AD-22).

## Requirements

- ATLAS-REQ-6 (FR-6): Dagster orchestrates schedules + retries via `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- ATLAS-REQ-22 (FR-22): Karpathy wiki + agent crews + CMS sync + Dagster triggers ← ATLAS-CAP-17
- ATLAS-CAP-17: Atlas's agent crews shall compile, lint, publish and answer over a wiki built from pipeline outputs, without writing pipeline data

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-6, ATLAS-REQ-22 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 9` (ledger key `epic-9`: done).
