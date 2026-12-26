---
id: 19
type: story
title: "A hostile project is contained while the service goes on answering"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-6]
invariants: [INV-1, INV-4, INV-9, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [6, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A hostile project is contained while the service goes on answering

## Description

A project that is written to break out reads, reaches and forges nothing outside its own run, by any way in that this epic has added. The service goes on answering meanwhile, and an honest run beside it ends well. The operator starts the second machine by hand for the cases that need it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test that the suite holds a case for each thing in the list below passes; the suite holds at least one case, of the kind of `P0-005`, `P0-012`, `P0-014`, `P0-016`, `P0-020` or `P0-023`, for each of these that the epic added: the attached folder of the host, the kept code and environments, the limits and quotas with their end `stopped`, the cancel, the list of hosts, the API with a person's token, the pages that show a project's own text, the change of a project's address and the fetch of a reported commit; a test fails while one of them has no case; each fault that the suite finds has a case of its own; every hostile case in scope reports that it was contained and has the record of its attempt, and its control run succeeds (gate `QG-004`); no marker of the project's code comes from a service process, and Kedro is absent from their loaded modules (INV-1); the project reads no file, secret or database of the service, and reaches no other run and nothing that is kept for another project (INV-4); a forged version, state or end of a run is refused or only makes the run's own result worse, and a run that exits early never reads as `succeeded` (INV-9); no packet goes to a host that nobody listed (INV-17); while the suite runs, the pages and the API answer, and an honest run beside it ends as `succeeded`; the cases that cannot harm the machine run on each change, and those that can harm the machine, that reach for other hosts or that read the host start only on a machine that is marked disposable; the suite holds the case `hook-flood` too, against the act that takes a report, which 177.2 added, and starts it only on a machine that is marked disposable; the folder's `README.md` says who sets up the second machine, how a session reaches it and starts the harness there, and which of these steps are the operator's, with no name and no address; on the disposable machine, `pixi run test-machine 176.19`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, Done when, and section Invariants, INV-1, INV-4, INV-9 and INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-30` and `pyforge-pipeline-workbench:AD-61`, and section Threat model
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-005`, `P0-012`, `P0-014`, `P0-016`, `P0-020` and `P0-023`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite, and section Exit Criteria, `QG-004`

## Notes

- Unknown: The operator starts the second machine by hand for the cases that need it.
- Gate `QG-004`. A hostile case whose protection already stands passes at once in the product, which has no switch that weakens it; its failing run, for the first sentence of `verify`, is the control run without the protection.
- Stories of other epics that this one names: 177.2, *The service takes a run's reports and marks each fact as reported*.
- Check beyond the criteria: a project whose check job lies about its datasets fails its own run and opens nothing (source: test design, the hostile case `false-plan`, which no scenario names; `pyforge-pipeline-workbench:AD-14`).
- The second machine is a second virtual machine on the workstation, which the operator runs by hand, with processors of its own and an isolated network between the two (ruling 79). The harness takes its address as a setting.
