---
type: epic
title: "The changes page has its input, and the marketplace wears the site's theme (spec-pyforge-steward CAP-168, CAP-171)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-168, STEWRD-CAP-171, STEWRD-REQ-44, STEWRD-REQ-8]
sources: []
companions: []
after: []
status: done
risk: low
---

# The changes page has its input, and the marketplace wears the site's theme (spec-pyforge-steward STEWRD-CAP-168, STEWRD-CAP-171)

## Description

Minted 2026-11-22 from the station Dream's entry of the same date on the operator, 2026-11-22: "Wire Up the input"; dark by default; one PR.
**HARD boundaries:**
- Every time in `changes.json` comes from the built commit, never the clock: an unmoved tree still hashes the same and skips its deploy.
- `marshal-status.json` and `herald-progress.json` stay open on `DW-steward-43-6-1`.
- The marketplace copies no site menu or header; herald gives its pages the header at assembly (herald Story 53.1).

## Outcome

Minted 2026-11-22 from the station Dream's entry of the same date on the operator, 2026-11-22: "Wire Up the input"; dark by default; one PR.

## Requirements

- STEWRD-CAP-168: the Pages deploy workflow is steward's duct
- STEWRD-CAP-171: a marketplace tree renders a Pages index from listings
- STEWRD-REQ-44 (FR-44): `docs/foundry/marketplace/index.yaml` shall use schema `pyforge.bmad-marketplace/v1` and stay compatible with `registry/estate.yaml`, each skill folder holding a `listing.yaml`. ← STEWRD-CAP-171
- STEWRD-REQ-8 (FR-8): `steward deploy dashboard --build` shall run the existing `dashboard-gen` pixi task (verb removed by Story 102.3). ← STEWRD-CAP-2, STEWRD-CAP-168

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-168, STEWRD-CAP-171 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 130` (ledger key `epic-130`: done).
