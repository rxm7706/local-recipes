---
id: 10
type: story
title: "A load gets the run's own write or its pinned version, and a pinned input is not saved over"
parent: epic-pyforge-pipeline-workbench-keep-every-dataset-version
covers: [DJKDRO-CAP-10, DJKDRO-CAP-18, E04-L10, E04-L18]
invariants: [INV-2, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [6, '174.17', '178.2']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A load gets the run's own write or its pinned version, and a pinned input is not saved over

## Description

Inside a run, a load gives the run's own write where there is one, and else the version that its request names. A save to a dataset that the request pins as an input is refused.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a load of the run's own write, of a pinned version and of a refused save pass (this Story's part of `P0-022`); a first run with no older version loads what one of its own earlier nodes wrote, and so does a run with an older version present (E04-L18); a load of a dataset that the run did not write returns the version that its request names, although a newer one was held since; a load for which the record names no version is refused with its reason and one next act (`pyforge-pipeline-workbench:AD-19`); a run whose code saves to a dataset that its request pins as an input has the save refused, and the pinned version stays as it was (E04-L10); a request whose pinned input holds no version is refused before anything runs (INV-2); where the registry names a flag for keeping rows in PostgreSQL, that call answers `capability_off` while the flag is off; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-every-dataset-version/epic-pyforge-pipeline-workbench-keep-every-dataset-version.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, lines 10 and 18
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-15` and `pyforge-pipeline-workbench:AD-19`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-022`

## Notes

- Stories of other epics that this one names: 174.17, *A requested run is fixed first, and then claimed by memory*; 178.2, *A run finds the fixed version of each input at its usual path*.
