---
id: 3
type: story
title: "A timer, a part turned off and a replay behave on Airflow as they do on Dagster"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow
covers: [PPLWKB-CAP-32, E24-R01]
invariants: [INV-25, INV-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '202.6', '202.8']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A timer, a part turned off and a replay behave on Airflow as they do on Dagster

## Description

A team on Airflow gets what a team on Dagster gets: its timers move over with no start lost, stay paused when the part goes off, and a replay runs in the product's own container.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests that hold the checks of `E23` pass against a real Airflow 3 (E24-R01). A timer keeps firing here until Airflow confirms its own schedule, and a hand-over that fails loses no start and doubles none; turning the part off leaves its timers paused, and a person turns each on; a replay of a run that executed in Airflow runs in the product's own container and says that the original did not run there; each sample that stops Airflow runs on the virtual machine, marked disposable, and never on the workstation; the scan and the keyboard walk of each page that changes pass; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E24: Run a pipeline in Airflow, Delivers and Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E23: Run a pipeline in Dagster, lines 1 to 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Timers

## Notes

- Unknown: the architect says how a timer's schedule is made in Airflow (spine, Explicitly deferred decisions); the product manager says which of `E23`'s checks hold for Airflow, since its line 4 speaks of Dagster's web server alone
