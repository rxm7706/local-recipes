---
id: 1
type: story
title: "The site is built from the product's folder as pages that load nothing from elsewhere"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [PPLWKB-CAP-39, E33-L01, E33-L08]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: ['195.1']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The site is built from the product's folder as pages that load nothing from elsewhere

## Description

One command builds the whole public site from files in the product's folder. The pages open from a plain file server and ask no other host for anything.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build, of every page from a plain file server and of a network that blocks and logs every other host pass; the build makes the whole site from files in the product's folder, as static pages that need no service behind them (E33-L01); the built pages are served from a plain file server and every page opens; on a network that blocks and logs every other host, every page is opened and no request leaves for another host, no cookie is set and no tracking script runs (E33-L08); the build reads no path outside the folder (`pyforge-pipeline-workbench:AD-56`); every sample of this Story that opens pages on a network that blocks and logs every other host runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, lines 1 and 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`

## Notes

- Unknown: the architect says which program builds the site from the product's folder; the designer draws the pages of the site (the Notes of Epic 200)
