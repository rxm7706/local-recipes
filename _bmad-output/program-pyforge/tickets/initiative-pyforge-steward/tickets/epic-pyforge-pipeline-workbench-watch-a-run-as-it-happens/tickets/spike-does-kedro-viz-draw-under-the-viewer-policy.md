---
id: 3
type: spike
title: "Does Kedro-Viz draw under the viewer policy?"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [PPLWKB-CAP-13, E02-L06, E02-L10]
invariants: [INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Does Kedro-Viz draw under the viewer policy?

## Description

The static build of a sample project's Kedro-Viz is served under the policy for pages that a project controls, on a second host name. A file says whether it draws, whether it needs the rights of its host's origin, and whether the page reaches anything that it must not.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. It adds no test of the product: the file is the measurement, and a row that fails is an answer and no failing test. `viewer-policy.md`, in `trials/` of the unit's folder `pyforge-pipeline-workbench/`, gives the row of the containment trial on Kedro-Viz as pass or fail; the build, made with the project's own version of Kedro-Viz and with usage reporting off, is served under the policy of `pyforge-pipeline-workbench:AD-52` on a host name of its own; the file says whether it draws there, and whether it needs the rights of its host's origin, with what follows for the viewers of several projects where it does; from the page, attempts to read or set the console's cookie, to call the console and to load an outside font each fail, the browser's request log holds the viewer host alone, and each attempt has a control run that succeeds where the policy is off; what the page can still send elsewhere is recorded and judged by no row; where the row fails, the file says that viewers stay off by default; every sample of this spike that tries to reach outside runs on the virtual machine alone, marked disposable, and never on the workstation; the measurement runs from the installed packages; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, lines 6 and 10
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-52`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What must be proved first, The containment trial, the row on Kedro-Viz
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Dependencies & Test Blockers, the row on Kedro-Viz under the viewer policy

## Notes

- It is the row of the containment trial that waits for `E02` (the spine, What must be proved first).
