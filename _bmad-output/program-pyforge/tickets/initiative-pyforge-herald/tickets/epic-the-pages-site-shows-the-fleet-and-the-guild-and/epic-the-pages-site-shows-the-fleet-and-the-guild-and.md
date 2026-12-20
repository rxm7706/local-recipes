---
type: epic
title: "The Pages site shows the fleet and the guild, and builds for any host without a flag (spec-pyforge-herald CAP-60)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-59, HERALD-CAP-60, HERALD-REQ-44, HERALD-REQ-45, HERALD-REQ-46, HERALD-REQ-47]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Pages site shows the fleet and the guild, and builds for any host without a flag (spec-pyforge-herald HERALD-CAP-60)

## Description

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M2),
via `bmad-spec` (HERALD-CAP-60, FR-12.1..FR-12.3; AD-21 amended). The workflow half of M2 is steward's (`pyforge-steward:STEWRD-CAP-168`,
Epic 102: `pages.yml` in upstream shape, the no-op skip, the six-hourly schedule, the artifact download, the release
zip) and the producer is atlas's (`pyforge-atlas:ATLAS-CAP-62`, Story 30.1); this epic is what herald renders from what they
hand it. **HARD boundaries:**
- Herald reads other stations only as data a Guild step of steward's workflow writes into a build input (HERALD-CAP-59's
  shape): no herald module or docsite tool imports `pyforge.steward`, and nothing herald runs calls `gh`. The `site` env
  gains no pyforge dependency.
- Nothing on a Pages page is live (AD-21, the placement rule). Each status page names its snapshot time and links the
  live view on Lane 1.
- `pages.yml` is steward's file; a herald story may name the input it needs and the Guild step that writes it, never edit
  the workflow.

## Outcome

Minted 2026-10-14 from the station Dream's Realization log entry of 2026-10-13 (the Pages deployment, redesigned; M2), via `bmad-spec` (HERALD-CAP-60, FR-12.1..FR-12.3; AD-21 amended).

## Requirements

- HERALD-CAP-59: the dossier shows which CI surfaces are not live, from the steward's own status answer
- HERALD-CAP-60: the Pages site shows the fleet and the guild, and builds for any host without a flag
- HERALD-REQ-44 (FR-11.1): The dossier shall show every CI surface that is not live, read from steward's committed status snapshot ← HERALD-CAP-59
- HERALD-REQ-45 (FR-12.1): The Pages build shall render the fleet board and the guild status page at build time from their build inputs ← HERALD-CAP-60
- HERALD-REQ-46 (FR-12.2): The Pages build shall fill the Kedro-Viz mount from atlas's export artifact and, with no artifact, exit 0 and hide the nav tile ← HERALD-CAP-60
- HERALD-REQ-47 (FR-12.3): The Pages build shall take the site URL from `actions/configure-pages` on every host, with no flag ← HERALD-CAP-60

## Done when

- Every story of this epic is done and requirements HERALD-CAP-59, HERALD-CAP-60 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 42` (ledger key `epic-42`: done).
