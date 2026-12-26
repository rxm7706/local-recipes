---
id: 1
type: story
title: "The product passes its tests with Vizro absent, and a dashboard is a part behind a flag"
parent: epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person
covers: [DJKDRO-CAP-29, DJKDRO-CAP-10, E25-L03]
invariants: [INV-20, INV-25, INV-26]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: ['195.1']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The product passes its tests with Vizro absent, and a dashboard is a part behind a flag

## Description

The build has no Vizro and every test still passes, and a dashboard reaches the product only through the seam for what a person looks at.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the build without Vizro, of the second form of the viewer seam and of the part's flag pass; the viewer seam has its second form, a web application of the project that serves one socket, with a test suite that runs against a sample viewer that is not Vizro (`pyforge-pipeline-workbench:AD-70`); the build installs no Vizro, and the product passes its whole suite (E25-L03); a build rule refuses core code that names Vizro or goes round the seam; the part states its flag and what it weakens, accessibility and how old the data may be (INV-25); with its flag off no page shows a tab, a link or any other sign of dashboards, and where the registry names a flag for opening a dashboard, that call answers `capability_off` while the flag is off; a chosen part that does not load refuses the act that needs it and names the part (INV-26); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person/epic-pyforge-pipeline-workbench-open-a-dashboard-as-a-signed-in-person.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E25: Open a dashboard as a signed-in person, line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Shared nouns and seams, Extension points
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-20, INV-25 and INV-26
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-5`, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-70`

## Notes

- Unknown: the operator says how far the product depends on Vizro
