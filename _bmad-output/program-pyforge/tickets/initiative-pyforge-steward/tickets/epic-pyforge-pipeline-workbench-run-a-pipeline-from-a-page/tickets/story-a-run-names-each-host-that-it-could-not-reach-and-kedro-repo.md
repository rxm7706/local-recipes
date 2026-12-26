---
id: 14
type: story
title: "A run names each host that it could not reach, and Kedro reports nothing"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-5, PPLWKB-CAP-6, E01-L09, E01-L10]
invariants: [INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [5]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run names each host that it could not reach, and Kedro reports nothing

## Description

A run reaches only the hosts that an administrator has listed for its project, and its page names each host that it could not reach. Kedro's own usage reporting is off unless an administrator allows it for the project.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list of hosts on the settings page, of an unreachable host on the run's page and of the leave for Kedro's usage reporting pass (this Story's part of `P0-013`); the cases of a job's connections, which 174.12 built, stay green; an administrator adds a host to a project's list and takes one off on its settings page, and an account that is no administrator cannot; a sample that calls one listed and one unlisted host gets its answer from the first and is refused the second, and the run's page and the API name the second; a run on a network that logs every call sends no usage report of Kedro, and after an administrator has allowed it for one project, on that project's settings page, where it is off by default, the runner no longer turns the reporting off in that project's runs, and still does in those of another; a project's own `.telemetry` file still decides inside it (ruling 95); the full test suite passes on a network that blocks and logs every host that nobody listed, with a browser on it that opens every page (INV-17); every sample of this Story that tries to reach a host that nobody listed runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 78); on the disposable machine, `pixi run test-machine 176.14`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the scan of the page, in both themes, finds nothing; the keyboard walk ends; the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 9 and 10, and section Invariants, INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-15` and `pyforge-pipeline-workbench:AD-57`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-013`, and section QA Infrastructure Setup (Pre-Implementation), the hostile-project suite
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections Information Architecture and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, state `psettings`

## Notes

- Stories of other epics that this one names: 174.12, *A job reaches a listed host through its door, and no other*.
- Check beyond the criteria: a host that leaves the list while a run waits is dropped at the claim, and the record names it (source: `pyforge-pipeline-workbench:AD-15`, *At the claim*).
