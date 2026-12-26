---
id: 1
type: story
title: "A developer outside the product tests a part of their own with the suite that the product's parts pass"
parent: epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote
covers: [PPLWKB-CAP-37]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: ['204.1']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A developer outside the product tests a part of their own with the suite that the product's parts pass

## Description

Each protocol of an extension point has one suite that a package from outside can install and run, and it is the suite that the product's own parts pass.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each suite run from a sample package outside the product's code, against a part that keeps the protocol and against one that breaks it, pass; each of the four protocols of `pyforge-pipeline-workbench:AD-7` has one suite that a developer installs from a package, without the product's source; a part that keeps its protocol passes; a part that breaks one call of it fails, and the failure names the call; every part that the release ships passes the same suite (`E17` line 4); it is written down how a package publishes its class under the entry-point group of its protocol, how it states the protocol version, and which command runs the suite; the suite needs no network and no running service of an install; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote/epic-pyforge-pipeline-workbench-add-a-part-that-someone-else-wrote.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E32: Add a part that someone else wrote, *Delivers* and *Done when*
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E17: See and switch the parts, line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-7`, `pyforge-pipeline-workbench:AD-71`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Folders, `conformance/`

## Notes

- Unknown: the architect says which package carries the suites and how a developer outside gets it, and whether what starts a run and what an agent can reach, which the spine draws as operations, take a package from outside
