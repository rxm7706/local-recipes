---
id: 9
type: story
title: "A person builds Kedro-Viz for a project in a container of its own"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [DJKDRO-CAP-13, E02-L06]
invariants: [INV-1, INV-4, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [2, 3, '174.14', '176.16']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person builds Kedro-Viz for a project in a container of its own

## Description

A person opens Kedro-Viz for a project, and the service builds it in a container as it does a run, keeps the built site and offers it. No process of the service runs the project's code for it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the view job, of its kept files and of a hostile project pass (this Story's part of `P2-006` and `P0-019`); opening Kedro-Viz for a project starts a `view` job with the sealed shape of every job, in the project's own environment and with usage reporting off (E02-L06); the job checks that the site is complete, and an incomplete build fails although the command ends with code zero; a hostile sample fails there as it does in `E01` (E02-L06, the hostile cases of `P0-005`); a second request for the same project, code, environment, versions shown and client version starts no new job (`pyforge-pipeline-workbench:AD-61`); where the install has one host name only, the viewer is off and the page offers the built site as a download; the viewer stands behind the `viewer` protocol and passes that protocol's test suite, and with its part off no page shows anything of it (`pyforge-pipeline-workbench:AD-7`); every sample of this Story that reads the host or reaches for other hosts runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); where the registry names a flag for building a view of a project, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, line 6
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-52`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-61`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Contract index, the row on the protocols of the extension points
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-019, P2-006

## Notes

- The blanking of the values of sensitive parameters in the built site is checked by 183.7, which builds the marking.
