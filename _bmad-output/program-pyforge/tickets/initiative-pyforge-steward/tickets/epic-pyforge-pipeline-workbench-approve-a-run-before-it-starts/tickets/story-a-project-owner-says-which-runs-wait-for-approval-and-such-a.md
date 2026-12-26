---
id: 2
type: story
title: "A project owner says which runs wait for approval, and such a run waits"
parent: epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts
covers: [PPLWKB-CAP-24, PPLWKB-CAP-11, E09-R01]
invariants: [INV-8, INV-20, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A project owner says which runs wait for approval, and such a run waits

## Description

A project owner decides which runs of the project wait for approval, and gives people the role of approver. Such a run stands as waiting once its request is fixed, and does not start.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the setting, of the approver role and of a run that waits, by each way in, pass (this Story's part of `P0-017`); an owner says on a page and through the API which runs of the project wait for approval, nobody else can, and the change leaves one audit event (E09-R01); the project has the role approver beside those of line 4 of `E05`, which an owner gives and takes away after a sign-in confirmed in the last 10 minutes (`pyforge-pipeline-workbench:AD-43`), with an audit event for each; a run of such a project moves to `waiting` once its fixed request is stored, and no run of it starts without an approval, whether it was asked from the console, the API, the command line or as a replay (INV-8); the run's page says that it waits for an approver and since when, and the person who asked can cancel it; with each flag off in turn the run is still held, because no flag turns the approval off (INV-20, `pyforge-pipeline-workbench:AD-5`); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts/epic-pyforge-pipeline-workbench-approve-a-run-before-it-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E09: Approve a run before it starts, Delivers and Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-44`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Run states
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns, the row `waiting`, and section Information Architecture, the row Project settings

## Notes

- Unknown: the product manager says by what an owner says which runs wait, for the whole project, for each pipeline or otherwise, and what the role approver may do besides approving, an owner who does not hold it included
