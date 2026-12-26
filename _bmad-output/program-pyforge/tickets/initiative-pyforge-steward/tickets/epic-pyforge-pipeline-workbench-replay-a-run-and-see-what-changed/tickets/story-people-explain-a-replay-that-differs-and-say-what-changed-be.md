---
id: 11
type: story
title: "People explain a replay that differs and say what changed between two runs"
parent: epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed
covers: [DJKDRO-CAP-20, E07-M2]
okrs: [OKR-13]
invariants: [INV-24]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/compare.html]
after: [10]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product
---

# People explain a replay that differs and say what changed between two runs

## Description

In watched sessions people read a comparison and a replay that differs, and say without help what changed and what a replay repeats. A signed record gives the count.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session finds a fault, and each fault that a session finds gets a test (this Story's part of `P0-004`); a person passes the first task by naming the changed parameter and the outputs, and fails it by naming a cause that the page did not give; a person passes the second by saying that the ingredients were the same and the result was not, and fails it by saying that the product is broken, or that somebody changed the data, as a fact; a signed record with commit, date, pages and result says how many people took part, how many passed each task and whether that is 8 of 10 (OKR-13, band proposed), which is a finding and no grade while the estate is the only user; a page that a fix changes passes the scan and the keyboard walk; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-13 and *What counts while the estate is the only user*
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People, the tasks on two runs and on a replay that differs
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-004`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/compare.html, the states `differ` and `replaydiff`
