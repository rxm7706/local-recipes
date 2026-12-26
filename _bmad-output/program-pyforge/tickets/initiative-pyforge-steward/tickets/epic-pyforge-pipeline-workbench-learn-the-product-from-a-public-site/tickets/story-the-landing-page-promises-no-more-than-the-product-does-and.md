---
id: 3
type: story
title: "The landing page promises no more than the product does, and every page says what the mark is"
parent: epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site
covers: [DJKDRO-CAP-39, E33-L03, E33-L04]
invariants: [INV-18, INV-21]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The landing page promises no more than the product does, and every page says what the mark is

## Description

A new reader learns on the first page what the product does and does not do, and on every page that the product is not affiliated with the Kedro project.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the sentence on every page and of the words that the site may not promise pass; the landing page says in plain words what the product does and what it does not do, and promises no more than the three words do (E33-L03); every page says that Kedro is a mark of LF Projects and that the product is not affiliated with or endorsed by LF Projects or the Kedro project, as the stress test words it, and the build fails when a page lacks it (E33-L04); the check of INV-18 reads the site too: no licence key, account or paid tier appears; the product's name stands as the PRD writes it, and no address or name of the site holds the Kedro mark (INV-21); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site/epic-pyforge-pipeline-workbench-learn-the-product-from-a-public-site.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site, lines 3 and 4
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Problem and users, *What the three words do not promise*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-18 and INV-21
- stress test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 13 and 65 to 68

## Notes

- Unknown: the operator says whether a trademark search has cleared the product's name; the designer draws the pages of the site (the Notes of Epic 200)
