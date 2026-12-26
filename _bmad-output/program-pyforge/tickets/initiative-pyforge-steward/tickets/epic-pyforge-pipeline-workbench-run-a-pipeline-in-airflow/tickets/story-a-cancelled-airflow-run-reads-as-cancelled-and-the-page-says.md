---
id: 2
type: story
title: "A cancelled Airflow run reads as cancelled, and the page says that Airflow lists it as failed"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow
covers: [PPLWKB-CAP-32, PPLWKB-CAP-11, E24-L01]
invariants: [INV-19, INV-24, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, '202.5']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A cancelled Airflow run reads as cancelled, and the page says that Airflow lists it as failed

## Description

A person cancels a run that Airflow executes. The product shows it as cancelled and says that Airflow lists it as failed, because Airflow has no cancelled state.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a cancel of such a run pass, against a real Airflow 3. A person cancels one from the page, and the service shows it as cancelled and says that Airflow lists it as failed, because Airflow has no cancelled state (E24-L01); the API's answer and each export of the run say the same; the cancel leaves an audit event, and a person without the right is refused; a task that Airflow fails by itself still reads as failed; the scan of the page, in both themes, finds nothing and the keyboard walk ends; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E24: Run a pipeline in Airflow, line 1
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
