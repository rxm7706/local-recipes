---
id: 10
type: story
title: "While a session is open a person looks at its dashboard and takes files from it"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-11, E31-L01]
invariants: [INV-7, INV-19, INV-27, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4, 6, 8, '195.2', '198.4']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# While a session is open a person looks at its dashboard and takes files from it

## Description

When the run ends, its page is the session: the dashboard, the files to take, what goes and what stays, and how long it stays open. The person can keep it open or end it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the session page, of its dashboard and of its files pass. When a run that keeps no data has ended well, its page shows the latest time at which the session ends and that it closes sooner when unused, what goes and what stays, and what 'removed' does not cover; the project's dashboard opens for the person who asked for the run, while they hold a grant, and reads the versions of this session through a door of its own, and a person without a grant is refused (INV-7); each file that a person takes is made by the exporter in a job with no network and no project code, and prints the run that it came from (INV-27); a notice comes 2 minutes before 15 unused minutes are over, and 'Keep it open', one press, counts as use; a notice comes 10 and 2 minutes before the latest end, which no press moves; 'End session now' asks once, and the session ends (E31-L01); the receipt says who took which file; who besides the person who asked may look at a session and end it is as the answer to the open question on it says; where the registry names a flag for running such a pipeline, that call answers `capability_off` while the flag is off; the scan of the page, in both themes, finds nothing and the keyboard walk ends; no request of the console leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, lines 1 and 8 and Done when
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-39`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-70`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-68`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state session

## Notes

- Unknown: the product manager says who besides the person who asked may look at a session and end it: the design has a second person looking, whom an end also stops, and PRD `E31` line 1 says 'its person'
- Needs the dashboards of `E25` (Story 198.4) and the exports of `E27` (Story 195.2). The sketch of the session is behind the text on its times (`ux-system-pyforge-pipeline-workbench.md`, Sketches that are behind).
