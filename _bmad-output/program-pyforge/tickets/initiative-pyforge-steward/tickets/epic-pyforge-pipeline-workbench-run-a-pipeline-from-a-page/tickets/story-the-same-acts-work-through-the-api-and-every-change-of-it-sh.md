---
id: 7
type: story
title: "The same acts work through the API, and every change of it shows"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [DJKDRO-CAP-5, E01-L17]
invariants: [INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [4, '175.13']
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The same acts work through the API, and every change of it shows

## Description

A script with a person's token reads a commit, starts a run, follows it to its end and reads its log through the API. The build shows each change of the API since the last release, and once the product has been offered outside, a changed or removed field of version 1 stops the build.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build's comparison with the last release and of a changed field after the first offer outside pass (this Story's part of `P1-022`); the cases of `P1-015`, `P1-018` and `P1-031`, which 174.17 and 175.8 built, stay green; a script with a person's token takes the sample project from the request to `succeeded` and reads its stored log; a walk through the list of operations finds an API route for each operation of the console (INV-22); a request that sets who asked, one that sets a state, one that sets a time and one that sets a result are each rejected (INV-9); a request that carries parameter values is refused; the build compares the API's description with that of the last release and shows each field that was added, changed or removed; before the first offer outside, the notes of each release name every field that the build showed as changed; for a release that is marked as offered outside, a changed or removed field of version 1 makes the build fail; a call that changes something and brings the cookie of a sign-in in place of a token is refused, and nothing is written but the record of the refusal (`pyforge-pipeline-workbench:AD-43`); `pixi run test 176.7`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, line 17, and section Invariants, INV-9 and INV-22
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-44` and `pyforge-pipeline-workbench:AD-47`, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-015`, `P1-018`, `P1-022` and `P1-031`

## Notes

- Until release Watch a request with parameter values is refused (`pyforge-pipeline-workbench:AD-15`).
- Stories of other epics that this one names: 174.17, *A requested run is fixed first, and then claimed by memory*; 175.8, *Every operation refuses a caller without a grant, by every way in*.
