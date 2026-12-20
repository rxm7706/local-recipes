---
type: epic
title: "Seed check stops waiting on its probes one at a time"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-13, MARSHL-REQ-117]
sources: []
companions: []
after: []
status: done
risk: low
---

# Seed check stops waiting on its probes one at a time

## Description

Minted 2026-10-12 from the station Dream's entry of the same date (seed check waits on its probes one at a time). It
closes Story 98.1's deferral, `DW-marshal-98-1`, at the operator's asks "start the flaky marshal tests fix" and "merge
2171 and rescope 2172". `marshal seed check` starts Doctor's delegation and then each tool's `--version` one after
another. That spends most of NFR-P1's five seconds, and a slow tool reads as missing. A fix under MARSHL-CAP-13 and FR-95, so
no CAP is minted and no flag is added. It is a new epic because Epics 11 and 12 (`seed check`) and Epic 98 are `done`.
First minted on PR #2172 with a second, test-only story. Story 98.1 fixed that story's cause first, so it was
withdrawn.
**HARD boundaries:**
- NFR-P1's 5 s budget does not change, and the probes keep testing the tool on PATH, never an in-process import.
- A successful Doctor delegation still wins over the local probes, and no finding's severity or type changes.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date (seed check waits on its probes one at a time).

## Requirements

- MARSHL-CAP-13: seed check in CI
- MARSHL-REQ-117 (FR-95): Update shall verify REFERENCED dependencies against their declared floors and report, without installing, anything missing or below floor ← MARSHL-CAP-15, MARSHL-CAP-13

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-13 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 99` (ledger key `epic-99`: done).
