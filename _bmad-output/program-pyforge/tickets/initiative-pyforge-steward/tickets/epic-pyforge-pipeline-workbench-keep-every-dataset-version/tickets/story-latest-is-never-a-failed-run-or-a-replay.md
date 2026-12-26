---
id: 12
type: story
title: "Latest is never a failed run or a replay"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [PPLWKB-CAP-18, E04-L19]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [11, '178.4']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# Latest is never a failed run or a replay

## Description

The store takes as latest the newest held version of a run here that succeeded and is no replay, or of an upload, and by nothing else.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of which version is latest pass (this Story's part of `P0-022`); a failed run, a replay and an upload in turn leave the latest version as the line says (E04-L19); the test suite marks the replay's version itself, because no replay exists before `E07`; of two runs of one pipeline that end in another order than they started, the version that was held last is latest (`pyforge-pipeline-workbench:AD-32`); the dataset page answers the question which version was the latest on a day for rows as it does for files; where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 19
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-32`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-022`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Unknown: the product manager, with the architect, says whether an owner's upload can give a version of rows to a store dataset, and from which forms of file
- 189.5, *A replay's versions never become latest, count for the last N or feed the next run*, shows the same with a real replay.
- Stories of other epics that this one names: 178.4, *A person asks which version was the latest on a day*.
