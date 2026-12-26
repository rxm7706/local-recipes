---
id: 15
type: story
title: "The command line lists a dataset's versions and orders their prune"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [PPLWKB-CAP-10, PPLWKB-CAP-18, E04-L13]
invariants: [INV-8, INV-15, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [14]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# The command line lists a dataset's versions and orders their prune

## Description

An owner lists the versions of a dataset and orders a prune from the command line, for files and for rows, under the same grants and the same record as the console.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list and of the prune from the command line pass (this Story's part of `P1-017`); the command lists the versions of a dataset and orders a prune by count, by age or of one named version, on files and on rows (E04-L13); it goes through the API, so the same grant and the same audit event apply; it shows what will go before anything goes, then removes that and nothing else, and each ledger row stays (INV-15); a caller without the owner's right is refused with the reason and one next act (INV-30); the record of a run that wrote a pruned version still opens; where the registry names a flag for pruning, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 13
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What the storage specification becomes, requirement 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-28`, the client package and its command
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-017`
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 67 and 71
