---
id: 3
type: story
title: "A replay is refused by its cause when an input, a branch, an address or a commit is gone"
parent: epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed
covers: [DJKDRO-CAP-10, DJKDRO-CAP-20, E05-L11.3, E07-L02]
invariants: [INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html]
after: [2, '187.15', '188.13', '178.8']
refined: false
hitl: false
risk: high
flag-exempt: standalone-product
---

# A replay is refused by its cause when an input, a branch, an address or a commit is gone

## Description

A replay that cannot take the original's ingredients is refused before it starts, and the person is told which cause it is.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of each cause of a refused replay pass (this Story's part of `P0-002`, `P0-030` and `P0-031`); after one input is pruned, after the commit's branch leaves the list, after a new repository address whose branches do not hold the commit, and after an owner blocks the commit, the replay is refused, and the page and the API name that cause and one next act (E07-L02, E05-L11.3, INV-30); no run is made; a commit that a force-push took off its branch is still replayed while that branch stays on the list and the commit is not blocked; whether a run can be repeated is worked out when its receipt is opened; where the registry names a flag for replaying a run, that call answers `capability_off` while the flag is off; the scan of each page of this Story, in both themes, finds nothing; the keyboard walk ends; each page works with scripts off, live updates excepted; no request leaves for another origin; the build check on the tokens passes; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E07: Replay a run and see what changed, line 2
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need, lines 11 and 14
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-46` and `pyforge-pipeline-workbench:AD-61`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, `P0-002`, `P0-030` and `P0-031`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns, *A refusal*, and Read a finished run as a receipt
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, the state `pruned`

## Notes

- Stories of other epics that this one names: 178.8, *An owner prunes versions after seeing what will go*.
