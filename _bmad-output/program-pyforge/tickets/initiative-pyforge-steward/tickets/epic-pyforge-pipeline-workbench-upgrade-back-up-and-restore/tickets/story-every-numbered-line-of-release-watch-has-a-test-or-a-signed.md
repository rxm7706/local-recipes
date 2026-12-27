---
id: 12
type: story
title: "Every numbered line of release Watch has a test or a signed review"
parent: epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore
covers: [PPLWKB-CAP-17, WATCH-R01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [3, 7, 8, 9, 10, '182.13', '183.10', '183.11', '183.5', '183.8', '183.9', '184.4', '184.6', '185.4', '185.5', '185.6']
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every numbered line of release Watch has a test or a signed review

## Description

A list of the release's numbered lines is compared with the tests and the signed reviews, and any line with nothing behind it is named.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the manifest, with a planted line of release Watch without a marker and a marker that names no line, pass (this Story's part of `P1-026`); the manifest of 178.11 gets the numbered lines of `E02`, `E03`, `E20`, `E18` and `E21`; a planted line without a marker is named, and so is a marker that names no line; for each of those lines, moved and held lines left out, and for each invariant in scope, it names a passing test or a signed review (gate `QG-003`); the lines and invariants of release Run stay covered; it runs from the installed packages and reads nothing outside the product's folder (`pyforge-pipeline-workbench:AD-56`); the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore/epic-pyforge-pipeline-workbench-upgrade-back-up-and-restore.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, sections E02, E03, E20, E18 and E21, the numbered lines
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-003`, section Test Coverage Plan, P1-026, and Appendix A, Tagging
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- It comes after every Story of the release that builds a numbered line; the watched sessions and walks that build none may end later.
- 178.11, *Every numbered line of the release has a test or a signed review*, builds the manifest.
