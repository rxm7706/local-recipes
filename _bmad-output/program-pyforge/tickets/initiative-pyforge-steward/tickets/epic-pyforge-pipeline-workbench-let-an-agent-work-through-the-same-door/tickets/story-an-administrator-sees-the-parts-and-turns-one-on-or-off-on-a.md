---
id: 8
type: story
title: "An administrator sees the parts and turns one on or off on a page"
parent: epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door
covers: [PPLWKB-CAP-21, E17-L02, E17-R01]
invariants: [INV-20, INV-26, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, docs/dreams/pyforge-pipeline-workbench.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# An administrator sees the parts and turns one on or off on a page

## Description

An administrator finds every part on one page, reads what each changes, and turns one on or off. Before turning one off, the page names the projects that depend on it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the parts page and of the names of dependent projects pass; under Administration, Parts, an administrator finds each part with what it changes, and turns one on after reading that, giving its address where it has one and checking the connection (E17-R01); before a part is turned off the page first names the projects that depend on it, two projects that keep rows in PostgreSQL among the test's cases (E17-L02); the page holds the table of what the product can promise in each place where a run can execute; each change leaves one audit event, as the same change by command does; a person who is no administrator is refused; with a part off, no page but this one shows a sign of it (line 3 of `E17`); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door/epic-pyforge-pipeline-workbench-let-an-agent-work-through-the-same-door.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-7`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, *Which parts are on*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states parts, turnon and turnoff
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, ruling 28

## Notes

- Unknown: the designer redraws the sketches of the parts page (ruling 46) and says what it shows for a part with no address; the product owner says whether another part has brought this page already
- Ruling 28 holds the page until the first part that a team chooses, which in the recommended order is the agent door. If another part has brought the page first, this Story, 194.9 and 194.12 are dropped at the revisit.
