---
id: 7
type: story
title: "From a run or a version a person opens the dashboard, reads what it shows and comes back"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [PPLWKB-CAP-29, PPLWKB-CAP-11]
invariants: [INV-15, INV-25, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, .claude/docs/kedro-ecosystem-knowledge-base.md]
after: [4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# From a run or a version a person opens the dashboard, reads what it shows and comes back

## Description

A person goes from a run or a dataset version to the project's dashboard, reads which versions it shows, and follows a link back to the project.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the links from a run and from a version and of the versions that a dashboard names pass; a run and a dataset version offer to open the dashboard, and a project's dashboards are listed with the versions that each shows; a dashboard opened from an older version shows that version and says that it is not the newest; each page of the dashboard names the versions and the run that it was made from, each as a link, and leads back to the project, placed as the answer to the open question on the source line says; the console says that a file saved with the dashboard's own button does not say where it came from, and points to the version; a run or version whose data was pruned offers no dashboard and says why (INV-15, INV-30); where the answer to the open question on it has one, a dashboard that runs elsewhere is listed as not known to show anything, and where it has none, no such entry stands; opening from a run marks the run as the answer to the open question on it says; where the registry names a flag for opening a dashboard, that call answers `capability_off` while the flag is off; the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, *Delivers* and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-15, INV-25 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-52`, `pyforge-pipeline-workbench:AD-70`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Pages the project controls* and *Dashboards, there and back*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components, *Source line*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states dashboards and board

## Notes

- Unknown: the architect says, with the designer, how the source line gets onto a page that the product does not draw; the architect says whether opening a dashboard marks the run with what the part weakens; the product manager says whether a dashboard that runs elsewhere is listed; the designer draws the pages of this Story (the Notes of Epic 198)
- Check beyond the criteria: the line on a file saved with the dashboard's own button comes from the design (source: EXPERIENCE.md, *Dashboards, there and back*).
