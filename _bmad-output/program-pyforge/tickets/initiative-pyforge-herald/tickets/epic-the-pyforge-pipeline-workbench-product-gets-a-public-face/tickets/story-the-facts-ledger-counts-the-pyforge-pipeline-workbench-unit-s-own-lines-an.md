---
id: 1
type: story
title: "the facts ledger counts the pyforge-pipeline-workbench unit's own lines and epics"
parent: epic-the-pyforge-pipeline-workbench-product-gets-a-public-face
covers: [HERALD-CAP-68, HERALD-REQ-65]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # `deck-facts`, a tool the repository runs on itself, reads one more kind of Spec unit; no option is named
---

# the facts ledger counts the pyforge-pipeline-workbench unit's own lines and epics

## Description

`deck-facts` reads a Spec unit that shares an initiative with a station: the unit's own epics, its capability lines by marker with those that carry none, and no status taken from the station's whole initiative, and its check walks the slide prototype too. The product's ledger, `presentations/pyforge-pipeline-workbench/facts.yaml`, is written with it, every row from a tracked file.

## Requirements

Verify: tests in `tests/scripts/test_deck_facts.py`, run by `pixi run -e pyforge-guild pytest tests/scripts/test_deck_facts.py -q`, are red first and green after: on a fixture unit in a station's initiative the ledger gives the unit's epics done of total, counts a line with no marker, gives 0 and not an omission for a marker no line carries, and holds no row with the status of the whole initiative; an unmarked or stale figure on a slide prototype is reported; the ledger rows of a fixture station deck, and of a fixture deck like `pyforge-unifying-strategy`, are the same before and after; `pixi run -e pyforge-guild deck-facts pyforge-pipeline-workbench` writes the ledger, with the Dream's status in it, and a second run writes nothing; both halves of herald's suite exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face.md
- guide — docs/how-to/presentation-deck.md, section Artifact dependency tree & editing surfaces
- standard — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md, section Source catalog
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68

## Notes

- the ledger holds no product name, so this Story waits on nothing
- the unit of `pyforge-unifying-strategy` also sits in steward's initiative, and that deck shows the rows it has today, so the new rule may not move them
- the Pages site publishes every deck's ledger in `facts.json`, so this one is public once it is on `main`
