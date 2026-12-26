---
id: 6
type: story
title: "A run's page follows the run live, and says what it last knew"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [DJKDRO-CAP-13, E02-L01, E02-L07]
invariants: [INV-7, INV-24, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [5]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run's page follows the run live, and says what it last knew

## Description

A person watches a run change on its page without reloading it. When the connection is lost, the page says as of when each state was known and never says that the run is still going.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the live stream, of a lost connection and of the grant on a stream pass (this Story's part of `P0-004` and `P1-023`); a node that starts, saves, succeeds or fails shows its new state on the graph and in the list without a reload (E02-L01); when the connection is cut, each state shows the time at which it was last known, `Running` reads as running as of that time, the clock stops and the page never says running alone (E02-L07); it tries again, shows the wait and offers to try now, as `EXPERIENCE.md` says under *Live Updates*; `Pause updates` holds the page still and says how many lines wait; a tab out of sight closes its stream and opens it again when it is seen, one browser holds no more streams than `pyforge-pipeline-workbench:AD-24` allows and further pages poll; when the supervisor's heartbeat is older than `pyforge-pipeline-workbench:AD-17` allows, the page shows its age; the stream checks the viewer's grant at the interval of `pyforge-pipeline-workbench:AD-24`, and after the test suite takes the grant away the stream closes with the words for ended access (INV-7); when a run ends while a person watches it, the page stays as it is and offers to show the receipt, and an ended run opens to its receipt first; every sample of this Story that stops a part of the service or cuts a machine off its network runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); where the registry names a flag for reading the live stream of a run, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, lines 1 and 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-24`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-17`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Live Updates
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, Rules of address
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-004, P1-023

## Notes

- `pyforge-pipeline-workbench:AD-24` binds a live stream from release Run on, and the PRD gives live states and the live log to `E02`; the stream is built here (the Notes of Epic 176).
