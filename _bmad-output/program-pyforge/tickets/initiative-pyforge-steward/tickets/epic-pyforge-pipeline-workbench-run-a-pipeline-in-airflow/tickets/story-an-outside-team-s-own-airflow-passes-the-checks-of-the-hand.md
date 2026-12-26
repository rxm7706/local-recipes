---
id: 4
type: story
title: "An outside team's own Airflow passes the checks of the hand-over"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow
covers: [DJKDRO-CAP-32, DJKDRO-CAP-11, E24-R01]
invariants: [INV-19, INV-25]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [2, 3]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An outside team's own Airflow passes the checks of the hand-over

## Description

A team outside the estate that runs Airflow installs the product and hands it its Airflow. The checks of the hand-over pass there, on the team's own install.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a check finds a fault, because it is a team's own install, which no test lane holds; each fix made here comes with a test. On the team's own install, a run asked for on a page executes in its Airflow and its record names each guarantee that Airflow does not give; a handed-over timer starts its pipeline once each time and never twice; a part that is turned off leaves its timers paused; a replay runs in the product's container and says so; a cancel reads as E24-L01 has it (E24-R01); people walk the pages of the Airflow part by keyboard and by screen reader and sign; each result stands in a signed record with commit, date and result, which names no person, team or machine; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E24: Run a pipeline in Airflow, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Scope and non-goals, the Releases table of the later releases
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 15

## Notes

- Unknown: the operator says which outside team that runs Airflow will try it; the estate has none
