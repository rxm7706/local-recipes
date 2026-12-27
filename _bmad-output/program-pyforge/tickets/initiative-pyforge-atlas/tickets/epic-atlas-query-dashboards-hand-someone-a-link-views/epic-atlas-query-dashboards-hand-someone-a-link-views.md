---
type: epic
title: "Atlas query dashboards — hand-someone-a-link views"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-45, ATLAS-CAP-46, ATLAS-CAP-47]
sources: []
companions: []
after: []
status: done
risk: low
---

# Atlas query dashboards — hand-someone-a-link views

## Description

Decomposes **`spec-atlas-query-dashboards`**
(`planning-artifacts/specs/spec-atlas-query-dashboards/SPEC.md`, ATLAS-CAP-44..ATLAS-CAP-47).

**Value delivered.** A `conda_forge_atlas.db` query stops being CLI-text-only: the 11 atlas query
CLIs gain linkable Panel/Bokeh views — static HTML fragments first, live filter/drill
layered on top — no SPA framework, no second data layer, and an air-gap-clean render
profile. Fenced off: the existing Vizro `dashboard/` module (Story 5.2's surface, reading
the Parquet catalog through the D1 BSL seam) is untouched — this lands as a separate
module under a non-colliding name, querying `conda_forge_atlas.db` directly.

## Outcome

Decomposes `spec-atlas-query-dashboards` (`planning-artifacts/specs/spec-atlas-query-dashboards/SPEC.md`, ATLAS-CAP-44..ATLAS-CAP-47).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
