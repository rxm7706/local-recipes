---
type: epic
title: "The kedro-viz prototype mirror retires"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-62]
sources: []
companions: []
after: []
status: done
risk: low
---

# The kedro-viz prototype mirror retires

## Description

Minted 2026-12-03 from the station Dream's entry of the same date, "The kedro-viz prototype mirror retires", on the operator's ruling of that day ("the stale kedro-viz prototype mirror can be deleted, its outdated and was a temporary prototype -- no longer needed, its dead weight"). Since Epic 12 the `kedro-viz-publish` workflow builds the export from the real atlas DAG (`spec-pyforge-atlas` ATLAS-CAP-62), so the dependency-free stub mirror under `src/prototype/packages/pyforge-atlas-kedro-viz/` proves nothing the real export does not, and it has drifted five pipelines behind atlas.

**HARD boundaries:**
- No capability text moves: the mirror is under no capability; the real export (ATLAS-CAP-62) is unchanged.
- History keeps the mirror: it is deleted, not archived.
- The lab's dependency table (`[feature.local-recipes.dependencies]`) is the operator's and is not edited, comments included.
- No flag (`type: chore`, `spec-feature-flag-governance` Q1). No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-12-03 from the station Dream's entry of the same date, "The kedro-viz prototype mirror retires", on the operator's ruling of that day ("the stale kedro-viz prototype mirror can be deleted, its outdated and was a temporary prototype -- no longer needed, its dead weight").

## Requirements

- ATLAS-CAP-62: the DAG export reaches Pages as a workflow artifact

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-62 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 57` (ledger key `epic-57`: done).
