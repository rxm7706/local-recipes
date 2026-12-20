---
type: epic
title: "The DAG export and the Vizro boards reach Pages as workflow artifacts (spec-pyforge-atlas CAP-62, CAP-63)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-62, ATLAS-CAP-63, ATLAS-REQ-70, ATLAS-REQ-71]
sources: []
companions: []
after: []
status: done
risk: low
---

# The DAG export and the Vizro boards reach Pages as workflow artifacts (spec-pyforge-atlas ATLAS-CAP-62, ATLAS-CAP-63)

## Description

Minted 2026-10-14 from the station Dream's entry of 2026-10-13 (the DAG export reaches Pages as an artifact) — the
operator ruling carried from the herald Dream's same-day entry *the Pages deployment, redesigned* — via `bmad-spec`
(ATLAS-CAP-62 amending ATLAS-CAP-41, ATLAS-CAP-63; FR-70, FR-71; AD-21 amended). Measured 2026-10-13: `docs/dashboard/kedro-viz/`
(11 MB, 215 tracked files) was last written 2026-08-15; `kedro-viz-publish.yml` has been `disabled_manually` since
2026-08-24 with no recorded reason; 23 first-parent merges since then touched the paths it watches, so the published
graph lags its DAG by two months; its builds took 92 to 137 s. Steward Epic 99 is done, so every job gets a `PAUSE_*`
switch and a registry row by the Story 99.2 convention. **HARD boundaries:**
- No server and no live data on Pages (the placement rule on the herald Dream); the live Vizro server and the console
  stay Lane 1 `/console/`.
- Nothing atlas runs commits to `main`, calls `deploy-pages`, or edits `pages.yml` / `dashboard.yml` (steward's and
  herald's); the artifact is the only handoff, and `/dashboard/kedro-viz/` keeps its URL.
- Zero third-party origins in anything handed to the Pages build (herald AD-21): plotly.js is vendored once, never
  `'cdn'`.
- `conf/local/credentials.yml` stays stubbed in the producer as today; AD-1 import boundaries hold (`pipelines/`,
  `datasets/`, `hooks.py` untouched; the exporter lives under `dashboard/` and `tools/`).
- The registry `docs/governance/ci-surfaces.yaml`, its schema and the `steward ci` duty are steward's: atlas names the
  switch and the row; the `paused-manually → live` move is the operator's gate, never a blocked row.
- A board with a declared access column is never exported statically (`sld:AD-10`): refuse, never warn.

## Outcome

Minted 2026-10-14 from the station Dream's entry of 2026-10-13 (the DAG export reaches Pages as an artifact) — the operator ruling carried from the herald Dream's same-day entry *the Pages deployment, redesigned* — via `bmad-spec` (ATLAS-CAP-62 amending ATLAS-CAP-41, ATLAS-CAP-63; FR-70, FR-71; AD-21 amended).

## Requirements

- ATLAS-CAP-62: the DAG export reaches Pages as a workflow artifact
- ATLAS-CAP-63: Vizro boards publish as static exports under `/dashboard/vizro/`
- ATLAS-REQ-70 (FR-70): Atlas's producer workflow shall hand the DAG export to the Pages build as a workflow artifact ← ATLAS-CAP-62 (amends ATLAS-CAP-41; FR-62's producer)
- ATLAS-REQ-71 (FR-71): Atlas shall publish the Vizro boards as static exports under `/dashboard/vizro/` ← ATLAS-CAP-63

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-62, ATLAS-CAP-63 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 30` (ledger key `epic-30`: done).
