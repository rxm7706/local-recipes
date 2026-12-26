---
id: 2
type: story
title: "A due timer requests its run with the rights that its setter holds at that moment"
parent: epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer
covers: [PPLWKB-CAP-16, E18-L02]
invariants: [INV-7, INV-8]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [1]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A due timer requests its run with the rights that its setter holds at that moment

## Description

When a timer falls due, the web process requests one run as the person who set it. A right that the person lost since is not used.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a due timer, of a grant taken away and of one start for each time pass, with a clock that the test sets (this Story's part of `P1-011`); the web process takes the timers that are due and calls the operation that requests a run as the person who set each one, once for each timer and time, also when it is restarted within that time; the run goes through the same permission check, fixed request and audit record as one that a person asked for (INV-8), and its page says that the timer started it and for whom; after the test suite takes the grant away the next start is refused and listed (E18-L02, INV-7); every sample of this Story that stops or kills a part of the service runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included, until the operator says otherwise (the Notes of Epic 174); the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer/epic-pyforge-pipeline-workbench-start-a-pipeline-on-a-timer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E18: Start a pipeline on a timer, line 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-25`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-4`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-44`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, row P1-011
