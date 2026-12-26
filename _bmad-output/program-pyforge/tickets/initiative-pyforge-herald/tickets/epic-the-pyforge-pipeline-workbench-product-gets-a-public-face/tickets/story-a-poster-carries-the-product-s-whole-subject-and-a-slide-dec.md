---
id: 3
type: story
title: "a poster carries the product's whole subject, and a slide deck is derived from it"
parent: epic-the-pyforge-pipeline-workbench-product-gets-a-public-face
covers: [HERALD-CAP-68, HERALD-REQ-67]
after: [2]
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # a poster and the slide deck derived from it; no code is named
---

# a poster carries the product's whole subject, and a slide deck is derived from it

## Description

The poster, one self-contained page in six act bands, is written to the infographic standard from the facts ledger. `deck-trio` derives the Infographic Deck from it.

## Requirements

Verify: the poster meets each floor of `infographic-standard.md`, measured as the standard says, and the README of the deck holds its one ledger row; it opens from disk with the network off; `pixi run -e pyforge-guild deck-facts pyforge-pipeline-workbench --check` reports 0 unmarked, 0 mismatch and 0 drifted; `pixi run -e pyforge-guild deck-trio pyforge-pipeline-workbench --deck` writes the Infographic Deck, and a second run writes nothing; a reviewer has looked at the full-page render at 1240 px

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face.md
- guide — docs/how-to/presentation-deck.md, section Write the poster
- standard — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68

## Notes

- gated: the operator's word; the poster's masthead and file name carry the product's name, PyForge Pipeline Workbench (operator rulings 65 to 68 of docs/dreams/pyforge-pipeline-workbench.md), and no trademark search has cleared it yet
- the poster joins the Pages gallery only if the operator says so (the epic's open question)
