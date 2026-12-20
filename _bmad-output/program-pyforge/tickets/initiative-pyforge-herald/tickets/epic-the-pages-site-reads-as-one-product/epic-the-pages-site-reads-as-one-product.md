---
type: epic
title: "The Pages site reads as one product (spec-pyforge-herald CAP-63)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-63, HERALD-REQ-51, HERALD-REQ-52]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Pages site reads as one product (spec-pyforge-herald HERALD-CAP-63)

## Description

Minted 2026-11-22 from the station Dream's entry of the same date and the operator's rulings of 2026-11-22 on the UX review of
the live site: all three audiences, "keep the look, share the header", dark by default, one PR. The site is one menu
over four shells today; Story 53.1 gives every page the one header and the dark default behind a flag, and Story 53.2
fixes what a reader on a phone or with a screen reader meets. **HARD boundaries:**
- One header component; no layout and no other station carries a copy of the menu (pyforge-herald:AD-23, amended 2026-11-22).
- The herald pages keep their display headlines, hero and full-width page.
- Authored poster and deck twins are not rewritten, and the Kedro-Viz mount is never written to.
- The Vizro export's and the marketplace's own markup and colours are atlas's and steward's (atlas Story 49.1, steward
  Story 130.2); herald only gives their pages the header at assembly.

## Outcome

Minted 2026-11-22 from the station Dream's entry of the same date and the operator's rulings of 2026-11-22 on the UX review of the live site: all three audiences, "keep the look, share the header", dark by default, one PR.

## Requirements

- HERALD-CAP-63: the Pages site reads as one product
- HERALD-REQ-51 (FR-15.1): Every page that herald renders or mounts shall carry one header, and default to the dark theme for a reader with no stored theme ← HERALD-CAP-63
- HERALD-REQ-52 (FR-15.2): Every page shall read at phone width without sideways scrolling, and name itself with a title and a description ← HERALD-CAP-63

## Done when

- Every story of this epic is done and requirements HERALD-CAP-63 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 53` (ledger key `epic-53`: done).
