---
id: 6
type: story
title: "A dashboard that nobody uses ends"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [PPLWKB-CAP-29, PPLWKB-CAP-10, E25-L04]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, .claude/docs/kedro-ecosystem-knowledge-base.md]
after: [3, 4]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A dashboard that nobody uses ends

## Description

A dashboard that was left open ends by itself, and its place on the machine is free again.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The test of a dashboard left open passes, with the clock injected so that no test waits out the time; after 15 minutes (proposed) without use, the run engine ends the dashboard's container (E25-L04); what counts as use is as the answer to the open question on it says, so that a page that only asks by itself does not keep the container alive; the place in the run budget is free again, and no volume of the view is left; the person who comes back is told that the dashboard was closed and can open it again (INV-30); the scan of each console page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-70`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Pages the project controls* and *Dashboards, there and back*

## Notes

- Unknown: the architect says which requests count as somebody using a dashboard; the designer draws the pages of this Story (the Notes of Epic 198)
