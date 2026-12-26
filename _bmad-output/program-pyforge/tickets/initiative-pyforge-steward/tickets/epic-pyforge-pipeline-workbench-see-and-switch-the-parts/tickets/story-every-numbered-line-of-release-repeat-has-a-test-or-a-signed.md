---
id: 7
type: story
title: "Every numbered line of release Repeat has a test or a signed review"
parent: epic-pyforge-pipeline-workbench-see-and-switch-the-parts
covers: [DJKDRO-CAP-21, REPEAT-R07]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [1, 2, 3, 4, 5, 6, '178.11', '187.5', '187.6', '187.7', '187.8', '187.9', '187.10', '187.11', '187.12', '187.13', '187.14', '187.15', '187.16', '187.17', '187.18', '187.19', '188.2', '188.3', '188.4', '188.5', '188.6', '188.7', '188.8', '188.9', '188.10', '188.11', '188.12', '188.13', '189.1', '189.2', '189.3', '189.4', '189.5', '189.6', '189.7', '189.8']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product
---

# Every numbered line of release Repeat has a test or a signed review

## Description

The coverage manifest of release Run takes the four epics of release Repeat too, and names each numbered line that has neither a test nor a signed review.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the manifest over the lines of release Repeat, with a planted line without a marker and a marker that names no line, pass (this Story's part of `P1-027`); for each numbered line of `E04`, `E05`, `E07` and `E17`, moved and held lines left out, and for each invariant in scope, it names a passing test or a signed review (gate `QG-003`); the lines of the earlier releases stay covered; it runs from the installed packages and reads nothing outside the product's folder (`pyforge-pipeline-workbench:AD-56`); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-see-and-switch-the-parts/epic-pyforge-pipeline-workbench-see-and-switch-the-parts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E04: Keep every dataset version, section E05: Give each person the access they need, section E07: Replay a run and see what changed and section E17: See and switch the parts, the numbered lines
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-003`, section Test Coverage Plan, P1-027, and Appendix A, *Tagging*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- It comes after every Story that builds a numbered line. The walks and the watched sessions hold none.
- Stories of other epics that this one names: 178.11, *Every numbered line of the release has a test or a signed review*.
