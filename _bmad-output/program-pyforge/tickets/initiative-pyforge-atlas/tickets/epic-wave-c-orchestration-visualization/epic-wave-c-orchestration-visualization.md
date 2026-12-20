---
type: epic
title: "Wave C — Orchestration & Visualization"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-6, ATLAS-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave C — Orchestration & Visualization

## Description

Move scheduling and retries off cron+bash; make execution observable.
**Wave gate:** Q2 (Dagster footprint + acquisition health) re-verified at wave
start — § 11 default adopted: on-demand/scheduled local invocation, no
persistent daemon unless Wave-G sensors force it; switch to an exit ramp only
on concrete deterioration.

## Outcome

Move scheduling and retries off cron+bash; make execution observable.

## Requirements

- ATLAS-REQ-6 (FR-6): Dagster orchestrates schedules + retries via `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- ATLAS-CAP-4: Atlas shall give the operator scheduled, retried, per-node-budgeted runs to watch, with every entry point on identical machinery

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-6 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 4` (ledger key `epic-4`: done).
