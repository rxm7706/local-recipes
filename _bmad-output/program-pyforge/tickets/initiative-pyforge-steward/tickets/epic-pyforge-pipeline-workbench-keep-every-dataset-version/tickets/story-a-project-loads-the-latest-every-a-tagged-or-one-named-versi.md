---
id: 11
type: story
title: "A project loads the latest, every, a tagged or one named version"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-10, DJKDRO-CAP-18, E04-L09]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [8, 10]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A project loads the latest, every, a tagged or one named version

## Description

A project's catalog entry can ask for the latest version of a store dataset, for all of them, for those with given tags, or for one by its id.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of one load of each kind pass; through the product's dataset class, one load each gives the latest version, all versions, the versions that carry given tags, and one named version (E04-L09); a load of the latest with tags takes it among the versions that carry those tags (`pyforge-pipeline-workbench:AD-32`); a version of a failed run loads by its id; a load of a pruned version is refused by name, with one next act; where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, line 9
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-32`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What the storage specification becomes, requirement 4

## Notes

- Unknown: the architect says in which shape a load of all versions, or of several tagged ones, reaches a node
- Tags come to a request with `E03` line 7, in release Watch.
