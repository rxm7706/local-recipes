---
id: 8
type: story
title: "A person who did not build the product finishes a sample run with the site alone"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [DJKDRO-CAP-39, E33-L03, E33-L09]
invariants: [INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [2, 3, 4, 7]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person who did not build the product finishes a sample run with the site alone

## Description

People who are new to the product use the site as their only help, walk it by keyboard and screen reader, and give an agent nothing but the address of its index.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a walk or a trial finds a fault, and each fault is fixed here and gets a test; a person who did not build the product starts at the landing page and finishes a sample run with the site alone, and the record says where they stopped or asked; a reader who is new to the product names two things that it does not do; an agent that gets only the address of `llms.txt` says what isolation does not protect against and names the page that says so, after the operator has asked for that agent session; a keyboard walk and a signed screen-reader walk from the landing page to the end of the first run finish every step, at each release (E33-L09); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, *Done when* and lines 3 and 9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-19
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor
