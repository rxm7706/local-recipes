---
id: 4
type: story
title: "an executive summary and the export set carry the product's own figures"
parent: epic-the-pyforge-pipeline-workbench-product-gets-a-public-face
covers: [HERALD-CAP-68, HERALD-REQ-68]
after: [3]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # `deck-export`, a tool the repository runs on itself, writes the deck's own rows; no option is named
---

# an executive summary and the export set carry the product's own figures

## Description

The executive summary and the three Marp sources tell the deck's story in short, and the Standard export set is derived from them. Their facts band shows the product's rows of the ledger, where `deck-export` today writes five of the fleet's.

## Requirements

Verify: a test is red first and green after: `deck-export` writes the band of the `pyforge-pipeline-workbench` deck from that unit's rows, and the band of a station deck and of the `pyforge-unifying-strategy` deck is as it was; `pixi run -e pyforge-guild deck-export pyforge-pipeline-workbench --format all` derives the infographic HTML and both pptx, each with its stamp; a second `pixi run -e pyforge-herald herald deck sync-all --slug pyforge-pipeline-workbench` reports the deck `unchanged`; `pixi run -e pyforge-herald python -m pyforge.herald.deck_versions` exits 0; `pixi run -e pyforge-guild deck-facts pyforge-pipeline-workbench --check` reports 0 unmarked, 0 mismatch and 0 drifted; both halves of herald's suite exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face.md
- guide — docs/how-to/presentation-deck.md, section Standard export set
- guide — docs/how-to/presentation-deck.md, section Write the summary and the Marp sources
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68

## Notes

- gated: the operator's word; the summary and each Marp source carry the product's name, PyForge Pipeline Workbench (operator rulings 65 to 68 of docs/dreams/pyforge-pipeline-workbench.md), and no trademark search has cleared it yet
- publishing the deck and the poster as artifacts is the operator's act and no part of this Story
