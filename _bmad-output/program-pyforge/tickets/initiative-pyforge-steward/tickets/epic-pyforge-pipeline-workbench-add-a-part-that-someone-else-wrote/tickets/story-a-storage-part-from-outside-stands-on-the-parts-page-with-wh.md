---
id: 4
type: story
title: "A storage part from outside stands on the parts page with what it weakens, and leaves no sign when off"
parent: epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote
covers: [DJKDRO-CAP-37, DJKDRO-CAP-11]
invariants: [INV-19, INV-20, INV-25, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html]
after: [1, 2, 3]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A storage part from outside stands on the parts page with what it weakens, and leaves no sign when off

## Description

A storage part that lives outside the product's code passes the suite, is listed and turned on, keeps a dataset under the same ledger, and leaves no sign once it is off.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of a storage part from outside, turned on and off, pass; a storage part in a package outside the product's code passes the suite of the storage protocol, is listed and turned on; a dataset that its owner keeps in it saves and loads with the same ledger rows, grants, digests and latest version as any other; the parts page shows the part with what it weakens, and each run that it touched names each of those (INV-25); a sample part declares each weakening of the closed list in turn; while the part is off, no page but an administrator's shows a sign of it, its acts are refused through every way in, and no check is passed over (INV-20); the ledger row, the grants, the digest and the prune order of a version that it keeps are made by the store and not by the part (`pyforge-pipeline-workbench:AD-35`); the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E32: Add a part that someone else wrote, *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-20 and INV-25
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-35`, `pyforge-pipeline-workbench:AD-71`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the state parts

## Notes

- Unknown: the architect says what holds back a part from outside that runs inside the store's process, the only writer of the store, and whether INV-17 binds what such a part sends
