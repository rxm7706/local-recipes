---
id: 5
type: story
title: "two docs pages and a dossier entry explain the product and its plan"
parent: epic-the-django-kedro-product-gets-a-public-face
covers: [HERALD-CAP-68, HERALD-REQ-69]
after: []
refined: false
hitl: false
risk: low
flag-exempt: docs-only   # two docs pages and one dossier entry
---

# two docs pages and a dossier entry explain the product and its plan

## Description

The docs site gains one explanation of what the product is and why, and one how-to for reading its planning set, each registered in `docs/map.yaml`. The dossier says in one entry, inside a section it already has, that the product is planned and that nothing of it is built.

## Requirements

Verify: `pixi run -e site pages-check` exits 0 on a build that holds both pages, each in the sidebar once, and the entry; each page names its `sources:` and its `verified:` date; no page and no entry types a count, and each calls `django-kedro` a working name; `pixi run -e pyforge-herald pyforge-herald-live-test` exits 0, the tests that close the dossier's section list and resolve its claims among them; a reader who follows the how-to finds the product's rulings, its requirements and its open questions

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-the-django-kedro-product-gets-a-public-face/epic-the-django-kedro-product-gets-a-public-face.md
- dream — docs/dreams/django-kedro.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-64
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/capabilities-pyforge-herald/capabilities-pyforge-herald.md, section HERALD-CAP-68

## Notes

- the pages use the working name, so this Story does not wait on the product's name; the refresh after the name is chosen changes it
- a page is public on GitHub Pages as soon as `main` deploys
