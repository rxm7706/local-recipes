---
id: 2
type: story
title: "The site has the pages that a newcomer needs, and a reference that leaves nothing out"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [PPLWKB-CAP-39, E33-L02]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The site has the pages that a newcomer needs, and a reference that leaves nothing out

## Description

A reader finds how to install the product, how to make a first run, what its main words mean, how to operate it and what isolation does not protect against.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the pages that must exist and of the reference pass; the site has a page for installation, the first run, the concepts (run, receipt, replay, the store, roles), the operations reference (commands, settings, limits, backup, upgrade) and what isolation does not protect against (E33-L02); the build finds every command and setting of the release in the reference, and fails when one is left out; the guides that ship in the release archive and the pages of the site are the same text (PRD `E06`, line 8); the list of what isolation does not protect against says no less than the spine's; the site holds nothing of any project; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet, line 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What this design does not protect against

## Notes

- Unknown: the designer draws the pages of the site (the Notes of Epic 200)
