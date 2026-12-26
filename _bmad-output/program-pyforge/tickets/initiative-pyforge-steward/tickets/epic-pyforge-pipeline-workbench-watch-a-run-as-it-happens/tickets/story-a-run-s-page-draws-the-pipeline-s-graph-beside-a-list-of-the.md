---
id: 5
type: story
title: "A run's page draws the pipeline's graph beside a list of the same facts"
parent: epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens
covers: [PPLWKB-CAP-13, PPLWKB-CAP-11, E02-L01, E02-L03, E02-L08]
invariants: [INV-19, INV-24, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A run's page draws the pipeline's graph beside a list of the same facts

## Description

A person who opens a run sees its pipeline as a graph with a state on each node, and can switch to a list that holds every fact the graph shows. Names and texts of a project stand there as text, never as page markup.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the graph, of the list and of project text pass (this Story's part of `P0-003`, `P0-019` and `P1-008`); the check job gives the graph's coordinates once for each commit and pipeline, with namespaces open and folded, the service checks that they are numbers and draws the picture itself, and no project markup reaches the page (`pyforge-pipeline-workbench:AD-51`); for one run the list holds every fact that the graph shows, name, state, time, what a node reads and what it writes, and a test compares the two (E02-L08); a node name and a log line that each hold a script tag show as text (E02-L03, hostile case `markup`); graph or list is one switch, remembered for each person; the graph is one stop for the Tab key, and the arrow keys, Home, End and Enter move in it as `EXPERIENCE.md` says under *Interaction Primitives*; a large graph with namespaces draws; at each width that `EXPERIENCE.md` names the page lays out as it says; a reported run's node states stand in the list as reported, a sample Dagster translation that reports through the hook among them; where a state is not known the page says so and does not leave it out; every sample of this Story that reaches outside or reads the host runs on the virtual machine alone, marked disposable, and never on the workstation; where the registry names a flag for reading a pipeline's graph, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens/epic-pyforge-pipeline-workbench-watch-a-run-as-it-happens.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E02: Watch a run as it happens, lines 1, 3 and 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-14`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-51`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, Widths
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Interaction Primitives
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, rows P0-003, P0-019, P1-008

## Notes

- Unknown: the product manager, with the designer, says what graph a reported run gets when the service cannot read its commit
- The sketch `watch.html` is drawn by the design; where it is behind, the text of `EXPERIENCE.md` wins (ruling 46).
