---
id: 3
type: story
title: "A dashboard runs in a container of its own, over the versions it shows"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [DJKDRO-CAP-29, DJKDRO-CAP-10]
invariants: [INV-4, INV-14, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1, 2]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A dashboard runs in a container of its own, over the versions it shows

## Description

The run engine starts a project's dashboard in a container of its own, with the chosen dataset versions at their catalog paths and nothing of the service within reach.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the view job, of the versions at their paths and of a hostile dashboard pass; the container has the sealed shape of every job: no root, no capability, no network device but loopback, a read-only root and one workspace (`pyforge-pipeline-workbench:AD-9`); the runner places the versions asked for at their catalog paths before the application starts, and their digests equal the ledger's; the application serves one Unix socket in its door under a path prefix, and only the gateway can enter the door's folder; a sample dashboard that looks for them finds no secret of its project, no credential of the service and nothing of another project (INV-4, INV-14); the definition of the dashboard is read from the project's code and from no form; the view counts against the run budget, and where none is free the person is told why and what to do next (INV-30); the job learns nothing about who watches; every sample of this Story that runs a hostile dashboard, floods it or reads the host from it runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, *Delivers*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E20: Use a project's secrets, line 7
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4, INV-14 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-70`
