---
id: 3
type: story
title: "A part written for another version of its extension point is refused"
parent: epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote
covers: [DJKDRO-CAP-37, DJKDRO-CAP-10, DJKDRO-CAP-11, E32-L03]
invariants: [INV-19, INV-26, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A part written for another version of its extension point is refused

## Description

IF a listed part states another version of its extension point's protocol than the service has, the service does not load it and says why.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a listed package with an older version number and of one with a newer number pass; a listed package whose part states an older version than its extension point has is refused at load, with the reason and one next act (E32-L03, INV-30), and so is one that states a newer version; the service still starts, and each other part goes on working; an act that needs the refused part is refused and names it, and nothing takes its place (INV-26); the refusal shows where the administrator lists parts, with both versions; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E32: Add a part that someone else wrote, line 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-71`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Consistency conventions, the row on what the first release keeps for later ones
