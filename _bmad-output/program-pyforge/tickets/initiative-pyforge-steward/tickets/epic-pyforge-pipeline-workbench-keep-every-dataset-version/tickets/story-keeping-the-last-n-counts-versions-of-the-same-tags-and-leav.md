---
id: 14
type: story
title: "Keeping the last N counts versions of the same tags and leaves replays out"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [PPLWKB-CAP-18, E04-L11]
invariants: [INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [12, '178.8']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# Keeping the last N counts versions of the same tags and leaves replays out

## Description

Where a project keeps the last N versions of a dataset, only versions with the same tags count, and a replay's versions do not.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the count of kept versions pass (this Story's part of `P0-022`); ten test runs and a replay, which the test suite marks itself, remove no production version (E04-L11); the count is taken among versions with the same tags; the owner's setting in the service wins over a number in the project's catalog (`pyforge-pipeline-workbench:AD-34`); a version that a waiting or a live run has fixed is not removed (`E19` line 8); each removed version keeps its ledger row, marked as pruned (INV-15); where the registry names a flag for pruning, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 11
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, lines 8 and 12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-32` and `pyforge-pipeline-workbench:AD-34`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-022`

## Notes

- Unknown: the product manager says whether a number of versions to keep removes rows by itself or only when an owner orders a prune, and where an owner sets that number
- Stories of other epics that this one names: 178.8, *An owner prunes versions after seeing what will go*.
