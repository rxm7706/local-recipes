---
id: 11
type: story
title: "A timed run leaves its files in a tray, and the tray is emptied"
parent: epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data
covers: [PPLWKB-CAP-31, PPLWKB-CAP-11, E31-L02, E31-L03]
invariants: [INV-7, INV-19, INV-29, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [4, 6, 8, '195.2']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A timed run leaves its files in a tray, and the tray is emptied

## Description

When a timer starts a run that keeps no data, the files that the timer names are made and the session ends. The files wait in a tray for a short time, and no working data goes with them.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the tray pass. When a timer starts such a run, the exporter makes the files that the timer names, they go into the tray and the session ends, after which the host lists no container, volume, table or file of it (INV-29); a listing of the tray while a session is open holds output files alone, and no database file, Parquet file of the lake or log of a session (E31-L03); the tray is a list on the timers page with each file, its run and the time at which it is deleted; a file is fetched by whoever the answer to the open question on it allows, and anyone else is refused; each file is deleted after 72 hours at most, or sooner where the owner says so, and one output left unfetched is gone after that time, with the receipt saying when it went (E31-L02); the receipt says who fetched each file, or that nobody did; the tray says that a file in it holds data; the scan of the page, in both themes, finds nothing and the keyboard walk ends; the page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data/epic-pyforge-pipeline-workbench-run-a-pipeline-that-keeps-no-data.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E31: Run a pipeline that keeps no data, lines 2 and 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-42`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Runs That Keep No Data
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 21

## Notes

- Unknown: the operator says who may fetch from the tray, and whether a file can be fetched more than once (PRD decision table; the design's open question); the architect says whether the daily backup of `E21` holds a file of the tray, since a copy there would outlive the 72 hours of `E31` line 2
- Needs the timer of `E18`, which the wait on Story 192.11 holds, and the exports of `E27` (Story 195.2).
