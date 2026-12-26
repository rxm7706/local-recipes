---
id: 2
type: story
title: "a deck tells what the product is and that nothing of it is built yet"
parent: epic-the-django-kedro-product-gets-a-public-face
covers: [HERALD-CAP-68, HERALD-REQ-66]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # the Story adds a deck folder, not a command, option, route or setting of any product; `PITCH_TITLES` holds no row for it yet, and without one the deck reads "PyForge Django-kedro"
---

# a deck tells what the product is and that nothing of it is built yet

## Description

The deck folder `presentations/django-kedro/` gains its README, the slide prototype in the six-act arc and the React deck extracted from it, in the Modernist look. It states the present, which today is a plan, and every figure on a slide is a marked fact.

## Requirements

Verify: from a clean install in the deck's folder `npm run extract` and `npm run build` succeed; `pixi run -e pyforge-herald deck-qa django-kedro` reports no finding, and a reviewer has looked at the contact sheet; `pixi run -e pyforge-guild deck-facts django-kedro --check` reports 0 unmarked, 0 mismatch and 0 drifted; `pixi run -e pyforge-guild deck-currency -- --deck django-kedro` reports no finding; a reader who has not seen the plan says, from the deck alone, what the product is for and what of it exists today

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-django-kedro-product-gets-a-public-face/epic-the-django-kedro-product-gets-a-public-face.md
- guide — docs/how-to/presentation-deck.md, section Author a deck in the repository
- standard — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md
- stress test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68

## Notes

- Unknown: the operator says whether herald's surfaces for this product may show the name before a trademark search has cleared it, and if not, what they call the product
- gated: the operator's word; the slides and the prototype's file name carry the product's name, PyForge Pipeline Workbench (operator rulings 65 to 68 of docs/dreams/django-kedro.md), and no trademark search has cleared it yet
- the deck states the present, so its first form is a plan deck; the refresh after the product's Run stage is a refresh run of its own
- `PITCH_TITLES` in `scripts/fleet_scan.py` gives a deck outside the station family its title; without a row the deck reads "PyForge Django-kedro"; its row reads as the answer to the open question of Epic 76 on its name says
