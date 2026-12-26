---
id: 2
type: story
title: "Past runs are found by project, pipeline, person and state"
parent: epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form
covers: [PPLWKB-CAP-14, PPLWKB-CAP-3, E03-L09]
invariants: [INV-7, INV-22]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [1, '177.5', '182.7']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Past runs are found by project, pipeline, person and state

## Description

A person finds a past run by its project, pipeline, person or state, and every list, run and log line has an address that can be sent. Somebody who may see the thing gets the same view from it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the four filters and of the three addresses pass (this Story's part of `P1-023` and `P2-008`); one list holds the runs made here and the reported ones, and a person finds past runs by project, pipeline, person and state; sorting and filtering are links and a form, so they work with scripts off and have an address; a run, a list and a log line each open the same view from their address in a second browser (E03-L09); a person without a grant gets the same page as for a thing that does not exist, and no row of a project that they may not see; the API gives the same list, page by page; where the registry names a flag for reading the list of runs, that call answers `capability_off` while the flag is off; the scan of each page that this Story ships or changes, in both themes, finds nothing; the keyboard walk ends with every step of the page done (INV-19); each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes (INV-31); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form/epic-pyforge-pipeline-workbench-start-a-run-from-a-typed-form.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form, line 9
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E03: Start a run from a typed form, the paragraph Delivers
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Information Architecture, Rules of address
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Component Patterns, the row Table
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-47`

## Notes

- Unknown: the product manager, with the designer, says whether the list also filters by where a run ran, as the design names it; the product owner, with the operator, says whether a `PPLWKB-CAP` line is added for the list of projects and the search of past runs
