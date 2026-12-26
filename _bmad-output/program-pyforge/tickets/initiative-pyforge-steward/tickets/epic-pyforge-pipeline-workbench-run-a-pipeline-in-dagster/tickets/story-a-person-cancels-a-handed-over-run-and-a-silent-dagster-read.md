---
id: 5
type: story
title: "A person cancels a handed-over run, and a silent Dagster reads as of its last word"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster
covers: [PPLWKB-CAP-32, PPLWKB-CAP-10, E23-R01]
invariants: [INV-24, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person cancels a handed-over run, and a silent Dagster reads as of its last word

## Description

A person can ask Dagster to cancel a run from the run's page. When Dagster stops answering, the page says what it last knew and at what time, and claims no more.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a cancel and of a Dagster that stops answering pass. A cancel from the page, the API or the command line calls the part's `cancel`, leaves an audit event and is refused to a person without the right; the page says that it asks Dagster for the cancel, and the run shows as cancelled once that is reported (E23-R01); where Dagster does not answer, a run that was going reads 'Running, as of' its last time, and no page says that it is going without that time; a part that does not answer refuses a cancel with the reason and one next act (INV-30); each sample that stops Dagster runs on the virtual machine, marked disposable, and never on the workstation; the scan and the keyboard walk of the page pass; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster/epic-pyforge-pipeline-workbench-run-a-pipeline-in-dagster.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, Delivers
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-27`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Key Flows, Flow 5
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section The bar for the interface

## Notes

- Unknown: the architect says when a handed-over run that nobody hears from becomes `lost`, since the spine states its 3 minutes for a reported run
