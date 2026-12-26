---
id: 7
type: story
title: "Every page of the site passes the scan in each build"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [PPLWKB-CAP-39, E33-L09]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [2, 3]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every page of the site passes the scan in each build

## Description

Each build checks every page of the site against the accessibility level that the console has to meet.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that a page with a planted fault fails the build passes; every page is scanned in each build against level AA of the Web Content Accessibility Guidelines 2.2 (INV-19, E33-L09); the scan covers every page that the build made, and a page that it skips fails the build; a planted fault of each kind that the scanner finds fails the build; every page works with scripts off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, line 9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19
