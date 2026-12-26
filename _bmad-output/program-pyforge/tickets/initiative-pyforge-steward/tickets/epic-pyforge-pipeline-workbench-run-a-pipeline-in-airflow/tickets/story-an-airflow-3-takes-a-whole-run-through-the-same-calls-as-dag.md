---
id: 1
type: story
title: "An Airflow 3 takes a whole run through the same calls as Dagster"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow
covers: [DJKDRO-CAP-32, DJKDRO-CAP-10, DJKDRO-CAP-11, E24-R01]
invariants: [INV-24, INV-25, INV-26, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, docs/reference/library-llms-full.md]
after: ['202.4']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An Airflow 3 takes a whole run through the same calls as Dagster

## Description

An administrator turns the Airflow part on and a project owner picks it. A run asked for on a page then executes in Airflow, with a record that names what Airflow does not give.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the executor protocol pass for the Airflow part, the same suite as for the other places, against a real Airflow 3. An administrator turns the part on by the address of an Airflow, on a listed host, and anyone else is refused; an owner picks Airflow for a project; a request is checked, fixed, sent for approval where the project asks and audited before it is handed over, and one Airflow task calls the client's `run` command with the dispatch id for the whole run (E24-R01); the part's `poll`, `cancel` and `link` answer; the run is tagged as handed to Airflow, and its record names each guarantee given up, with one sentence for each on the run page (INV-25); a part that is off or does not answer refuses the act with the reason and one next act, and nothing runs elsewhere (INV-26); the service loads no library of Airflow; where the registry names a flag for an act of the Airflow part, that call answers `capability_off` while the flag is off; the scan of each page, in both themes, finds nothing and the keyboard walk ends; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow/epic-pyforge-pipeline-workbench-run-a-pipeline-in-airflow.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E24: Run a pipeline in Airflow
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-26`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states turnon and parts

## Notes

- Unknown: steward says how the tests get an Airflow 3, which the library catalog does not list; the architect says which Airflow versions are supported, how the task reaches the team's Airflow and how the service signs in to it
