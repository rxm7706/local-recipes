---
id: 4
type: story
title: "A secret that a run prints is masked before anyone reads it"
parent: epic-pyforge-pipeline-workbench-use-a-project-s-secrets
covers: [DJKDRO-CAP-15]
invariants: [INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [3, '182.7']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A secret that a run prints is masked before anyone reads it

## Description

A secret that stands in a run's log or in an error message is replaced by its name before anyone can read the text. A secret that a project prints in another form is not caught, and the guide says so.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each way that a secret reaches the log pass (this Story's part of `P0-008`); a run prints its secret plain, across a cut of a long line, across a partial line, in two writes, in an error, around a restart of the supervisor and after the secret has changed, and each time the stored log, the live page, the API and the record hold its name and not its value (INV-12, hostile case `secret-echo`); for a secret of several lines each line of 8 characters or more is masked; a secret printed reversed is not caught, a secret put in a dataset name, file name, tag, parameter or host name is not masked (`secret-in-fields`), and the guide says both; every sample of this Story that floods a log or stops a part of the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets/epic-pyforge-pipeline-workbench-use-a-project-s-secrets.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-12
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-23`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section QA Infrastructure Setup, the hostile cases `secret-echo` and `secret-in-fields`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P0-008
