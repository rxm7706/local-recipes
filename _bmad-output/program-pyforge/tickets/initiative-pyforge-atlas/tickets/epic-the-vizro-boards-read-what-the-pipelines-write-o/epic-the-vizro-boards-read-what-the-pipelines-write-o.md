---
type: epic
title: "The Vizro boards read what the pipelines write, on Pages too (spec-pyforge-atlas CAP-63 amended, CAP-69, FR-71, FR-77)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-63, ATLAS-CAP-69, ATLAS-REQ-77]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Vizro boards read what the pipelines write, on Pages too (spec-pyforge-atlas ATLAS-CAP-63 amended, ATLAS-CAP-69, FR-71, FR-77)

## Description

Minted 2026-10-19 from the Dream entry of that date and the operator's rulings ("Data-first + 10 rewires",
"Public-only Pages", "Weekly + on push"). With Epics 34-36 filling the stores, 31 of the 34 boards still rendered
honest-empty: the Pages job had no data, the dashboard read another data root than Kedro writes, and 20 of the 27
board paths were no catalog entry's `filepath`. **HARD boundaries:** the Pages job runs public sources only (no secret,
no `PYFORGE_ATLAS_CREDENTIALED`, BigQuery off; AD-11); a board's dimension names stay; the export never publishes a board
that declares an access column (`sld:AD-10`). Stories 37.5-37.10 are the boards no pipeline feeds, at backlog by ruling. (amended 2026-11-01 in place: Stories 37.5-37.10 were minted backlog by the 2026-10-19 ruling and built on 2026-10-23 on the operator's go-ahead; all six are done, each behind `pyforge.atlas.board_projections`, EGM audit ATL-D-R6)

## Outcome

Minted 2026-10-19 from the Dream entry of that date and the operator's rulings ("Data-first + 10 rewires", "Public-only Pages", "Weekly + on push").

## Requirements

- ATLAS-CAP-63: Vizro boards publish as static exports under `/dashboard/vizro/`
- ATLAS-CAP-69: the Vizro boards read the datasets the pipelines write
- ATLAS-REQ-77 (FR-77): The Vizro boards shall read the datasets that the pipelines write ← ATLAS-CAP-69

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-63, ATLAS-CAP-69 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).
