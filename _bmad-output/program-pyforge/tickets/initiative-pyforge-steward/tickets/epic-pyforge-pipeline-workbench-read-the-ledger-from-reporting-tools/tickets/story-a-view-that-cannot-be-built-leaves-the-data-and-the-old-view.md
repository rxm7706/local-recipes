---
id: 3
type: story
title: "A view that cannot be built leaves the data and the old view, and the run page says why"
parent: epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools
covers: [PPLWKB-CAP-34, PPLWKB-CAP-10, PPLWKB-CAP-11, E13-L01, E13-L02]
invariants: [INV-19, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md]
after: [2]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A view that cannot be built leaves the data and the old view, and the run page says why

## Description

IF a version's view fails to build, the version is kept, the earlier view goes on answering, and the run's page shows the failure and its cause.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a version whose columns break the view pass; a run writes a version whose columns break the view: the version is held, loads as any other and keeps its ledger row, and the earlier view stands and still answers with the earlier version (E13-L01); the run page shows that the view failed, its cause and one next act, and the API gives the same (E13-L02, INV-30); a later version whose view builds takes the place of the old view; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools/epic-pyforge-pipeline-workbench-read-the-ledger-from-reporting-tools.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E13: Read the ledger from reporting tools, lines 1 and 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-36`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Accessibility Floor

## Notes

- Unknown: the product manager says whether a view that fails changes anything about the state of its run; the designer says how the run page shows a failed view, which no sketch holds
