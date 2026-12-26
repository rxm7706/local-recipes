---
id: 6
type: story
title: "Two runs stand side by side, and equal outputs are told by their digests"
parent: epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-20, E07-L04]
invariants: [INV-19, INV-30, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/compare.html]
after: [2, '187.9']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# Two runs stand side by side, and equal outputs are told by their digests

## Description

A person picks two runs and reads what differs between their records and which outputs are equal.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the comparison of two runs pass (this Story's part of `P0-002`); the page sets the two records side by side, opens only what differs and names a changed parameter; two outputs with one digest read as equal; a pruned or unreadable version, and two digests of different kinds, read as not comparable with the reason (E07-L04, `pyforge-pipeline-workbench:AD-63`); the first sentence of the page counts equal, different and not comparable; no page says that one change caused another; a person with no access to one of the runs gets the answer that the design gives; the comparison is reached from a receipt and from the list of runs, and has an address that opens it for anyone who may see it; where the registry names a flag for comparing runs, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed, Delivers and line 4
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-63`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-002`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Lay two runs side by side
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/compare.html, the states `differ`, `equal`, `notcomp`, `empty` and `half`

## Notes

- Unknown: the product manager says whether runs of two different projects may be compared
