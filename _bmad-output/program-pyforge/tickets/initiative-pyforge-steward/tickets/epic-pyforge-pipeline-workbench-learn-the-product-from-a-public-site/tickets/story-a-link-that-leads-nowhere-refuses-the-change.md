---
id: 5
type: story
title: "A link that leads nowhere refuses the change"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [PPLWKB-CAP-39, E33-L07]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A link that leads nowhere refuses the change

## Description

A change that would leave a broken link on the site does not land.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of one broken link to a page and one to a heading pass; continuous integration refuses a change that leaves a link on the site leading nowhere, whether to a page or to a heading (E33-L07); the refusal names the page, the link and the target; whether a link to another site is checked too is as the answer to the open question on it says, and the test lane reaches no other host; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, line 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`

## Notes

- Unknown: the product manager says whether a link to another site is a link that PRD `E33` line 7 binds
