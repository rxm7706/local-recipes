---
type: epic
title: "A landing under the CI master switch names every gate it stopped"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-292, MARSHL-REQ-239]
sources: []
companions: []
after: []
status: done
risk: low
---

# A landing under the CI master switch names every gate it stopped

## Description

Minted 2026-10-14 from the station Dream's entry of the same date (the master switch's surfaces at merge), at the
operator's ask "chain it here". Story 100.1 lists a surface from its declared state and its own switch, so a landing
made while `PAUSE_ALL_CI` is on names the master (steward Story 103.1 gives it a row) and none of the surfaces it
skipped. Steward 103.1 marks each of those surfaces `paused`, with `paused_by_master: true`, and this epic reads that
field. A fix under MARSHL-CAP-292, so no CAP is minted and no flag is added. It is a new epic because Epic 100 is `done`. Its
one story waits on steward 103.1, a cross-station gate held as its `blocked` ledger row; 103.1 merged
(`a6cf663539`) while this chain was open, so the operator's flip can follow this chain's merge.
**HARD boundaries:**
- Steward stays the one reader of the pause state: marshal never reads `PAUSE_ALL_CI`, the registry or a workflow
  file, and derives no gating of its own.
- The record keeps MARSHL-CAP-292's shape and the PR-body line its format. With the master off, or from a steward without
  the field, a landing writes exactly what Story 100.1 writes.
- The story's ledger key is minted `blocked` on steward 103.1, a cross-station gate the operator flips.

## Outcome

Minted 2026-10-14 from the station Dream's entry of the same date (the master switch's surfaces at merge), at the operator's ask "chain it here".

## Requirements

- MARSHL-CAP-292: a dispatch landing records which CI surfaces were paused when it merged
- MARSHL-REQ-239 (FR-239): WHEN `pyforge.marshal.landing_ci_pauses` is on, the dispatch landing shall read `pyforge steward ci status --json` once and record the paused CI surfaces ← MARSHL-CAP-292

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-292 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 101` (ledger key `epic-101`: done).
