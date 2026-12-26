---
id: 4
type: story
title: "The form of such a pipeline says what removed does not cover and asks what to make"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-11, E31-L08]
invariants: [INV-19, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [3, '195.2', '198.1']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The form of such a pipeline says what removed does not cover and asks what to make

## Description

Before anyone starts a pipeline that keeps no data, its form says what the word removed does not cover. It asks what the person wants at the end.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the form's words and of its choice pass. Before a first run of a pipeline that keeps no data can be started, its form says that 'removed' does not cover disk blocks, a host's own snapshots or a file that somebody took (E31-L08), and a person reads the page; the form asks what is wanted at the end, a dashboard to look at or a file, and offers only what the parts that are on can make, so that with dashboards off no dashboard is offered; on a timer only a file is offered; the same choice is a field of the request in the API (INV-22); where the registry names a flag for running such a pipeline, that call answers `capability_off` while the flag is off; the scan of the page, in both themes, finds nothing and the keyboard walk ends; the page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, line 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-39`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state nform
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, Sketches that are behind

## Notes

- Needs the typed form of `E03`, which the wait on Story 192.11 holds, the dashboards of `E25` (Story 198.1) and the exports of `E27` (Story 195.2).
