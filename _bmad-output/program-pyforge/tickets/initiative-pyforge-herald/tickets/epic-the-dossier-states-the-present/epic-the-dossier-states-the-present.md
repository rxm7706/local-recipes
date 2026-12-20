---
type: epic
title: "The dossier states the present (spec-pyforge-herald CAP-64; CAP-46 amended)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-64, HERALD-REQ-48, HERALD-REQ-53]
sources: []
companions: []
after: []
status: done
risk: low
---

# The dossier states the present (spec-pyforge-herald HERALD-CAP-64; HERALD-CAP-46 amended)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "can we clean up the content, remove old historical items make it current only and do a full overhaul to ensure accuracy, readability and relevance", by a "Fresh source read", with the page "also meant to introduce the fleet to a newcomer" and left as "status plus per-station facts". A read of the live dossier against main `c5fbba0bb4` found its counted figures current and its prose not: about sixty lines told of earlier reads, counts typed into sentences had drifted, and one note pointed at a page that does not exist.
**HARD boundaries:**
- The A→B section and § 10 keep their `asserts:` and their one date; `test_dossier_cutover_claims.py` is not loosened.
- No flag: documentation, and one more counted figure on a page that already shows counted figures.
- The dossier's components and look do not change, and the removed history gets no second page.
- The convention gaps the cross-fleet section listed are not fixed here; each is its owning station's chain.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26: "can we clean up the content, remove old historical items make it current only and do a full overhaul to ensure accuracy, readability and relevance", by a "Fresh source read", with the page "also meant to introduce the fleet to a newcomer" and left as "status plus per-station facts".

## Requirements

- HERALD-CAP-64: the dossier states the present
- HERALD-REQ-48 (FR-12.5): The docs-site build shall count every dossier figure, name its build on every page it owns and publish `/llms.txt` for agents ← HERALD-CAP-61, HERALD-CAP-46
- HERALD-REQ-53 (FR-12.6): The dossier shall state what the tree is today, to one outline, and name no earlier read of it ← HERALD-CAP-64

## Done when

- Every story of this epic is done and requirements HERALD-CAP-64 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 55` (ledger key `epic-55`: done).
