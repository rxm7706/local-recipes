---
id: 16
type: story
title: "The store warns above one dataset size and refuses above another"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-10, DJKDRO-CAP-18, E04-L15]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [6]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# The store warns above one dataset size and refuses above another

## Description

A dataset that grows past one size is saved with a warning, and past a second size it is refused, with the advice to keep it as a file.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a save on each side of each of the two sizes pass (this Story's part of `P2-002`); with the sizes that the store trial set, a save above the first goes on and is warned about, where the answer to the open question says the warning shows; a save above the second is refused, and the refusal names one next act: keep the dataset as a file (`E19`) (E04-L15, INV-30); where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 15
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Explicitly deferred decisions, the row on the sizes at which rows warn and refuse
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P2-002`

## Notes

- Unknown: the product manager says where the warning shows; the product manager, with the architect, says how the size that refuses a save stands to the limit on the rows of a run (`E01` line 18, `pyforge-pipeline-workbench:AD-60`)
