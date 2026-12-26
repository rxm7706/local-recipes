---
id: 4
type: story
title: "An agent reads the whole site from its llms.txt index"
parent: epic-django-kedro-learn-the-product-from-a-public-site
covers: [DJKDRO-CAP-39, E33-L06]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/arch-spine-django-kedro-2026-12-23/arch-spine-django-kedro-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prfaq-django-kedro-2026-12-23/prfaq-django-kedro.md, docs/dreams/django-kedro.md]
after: [2]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An agent reads the whole site from its llms.txt index

## Description

The build writes an index for agents and one file with the full text, from the same pages that people read.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that every page of the site stands in both passes; the build writes an `llms.txt` index and one file with the full text from the same pages (E33-L06); every page of the site stands in both, and a page that is added without standing there fails the build; neither file holds anything that the pages do not; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-django-kedro-learn-the-product-from-a-public-site/epic-django-kedro-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/django-kedro/prd-django-kedro-2026-12-23/prd-django-kedro-2026-12-23.md, section E33: Learn the product from a public site, line 6
