---
id: 4
type: story
title: "A run's page gives its state, the step that goes on and its stored log"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page
covers: [PPLWKB-CAP-5, PPLWKB-CAP-11]
invariants: [INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [3]
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run's page gives its state, the step that goes on and its stored log

## Description

A run has one address for life, and its page gives the state, the step that goes on before it starts, and the stored log. A person who opens the page later or with scripts off reads the same facts.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the page of a run in each state that this Story shows, of its failed node and of its stored log pass (this Story's part of `P1-023`, `P2-008` and `P1-024`); one address shows the run from `requested` to its end; while a run is `requested` the page names the step that goes on: reading the commit, installing packages or checking; a run that is queued, runs, has succeeded or has failed shows the word and shape that `EXPERIENCE.md` gives for its state, and of the actions named there only `Go to the error` and `Change and run`, which opens the run form: Cancel comes with 176.9, and replay, compare, export and pausing updates come with their own epics; a run whose packages could not be installed reads Refused and not Failed, and the install output opens from the page; a failed run names the node that raised and the type of its error, which this Story has the runner send through its door and the record keep as `reported`, and `Go to the error` opens the stored log at its last lines; the stored log opens from the page, line by line under the numbers that the service gave, with each cut marked; a log line that holds a script tag is shown as text (`pyforge-pipeline-workbench:AD-51`); the page shows the state of the moment at which it was opened and the time of that moment, with a link to refresh it, because the live stream comes with `E02`; the journey steps of `P1-024` that end on this page can be done on an installed machine; a caller without a grant on the project, an administrator among them, gets neither the page nor a line of the stored log (INV-7); `pixi run test 176.4`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there; the log is read through a registered operation, which carries no flag (ruling 82); the scan of the page, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); the page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31)

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page/epic-pyforge-pipeline-workbench-run-a-pipeline-from-a-page.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, Delivers, and section Shared nouns and seams, the states of a run
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-4`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-23` and `pyforge-pipeline-workbench:AD-51`, and section Run states
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P1-023`, `P1-024` and `P2-008`, and section NFR Test Coverage Plan, Interface and access
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns, Watch the graph and the log and How It Is Built
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html, states `preparing`, `queued`, `running`, `ended`, `failed` and `envfail`

## Notes

- The runner's report of the failed node and of the type of its error is built here; the states of all other nodes are `E02`'s.
