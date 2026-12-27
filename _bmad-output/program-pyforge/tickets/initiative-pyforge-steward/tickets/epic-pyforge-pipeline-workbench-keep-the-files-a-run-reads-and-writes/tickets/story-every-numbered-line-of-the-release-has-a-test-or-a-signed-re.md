---
id: 11
type: story
title: "Every numbered line of the release has a test or a signed review"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [PPLWKB-CAP-9, RUN-R01]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md]
after: [10, '175.15', '176.20', '176.22', '177.8', '177.11']
refined: true
hitl: true
risk: low
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Every numbered line of the release has a test or a signed review

## Description

A manifest names, for each numbered line of the four epics of release Run, the test or the signed review that proves it, and says which line has neither. When none is left without one, gate `QG-003` passes.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the manifest, with a planted line without a marker and a marker that names no line, pass (this Story's part of `P1-025`); `pixi run check-lines`, a task that this Story adds to the product's folder, reads the manifest and exits 0 only when no numbered line and no invariant in scope is left without its proof; the manifest reads the markers of the tests, the signed reviews in `evidence/<commit>/reviews/` of the product's folder, and the list of the numbered lines in `contracts/numbered-lines.toml` there, which gives each id, its release, whether it moved or is held, and the PRD version that it was copied from (ruling 103); the risks of release Run stand the same way in `contracts/risk-register.toml` there (proposed), each with its id, its score and the test, the Story or the signed record that closes it, with their count and the version of the test design that they were copied from, and a risk left out while the count stays makes the command exit with another code; the version of the PRD in force is a setting that whoever runs the command gives, the command refuses to run without it, and it exits with another code when the list gives another version; a planted line without a marker is named, and so is a marker that names no line, and each makes the command exit with another code; a line that has two ids in the tickets counts only when each of the two has its proof; a signed review counts only when `check-record`, the command of 174.33, passes it, so one that lacks a field, that the operator did not commit, that names a failure still open, or whose pages have changed since it was made is named as due again; for each numbered line of `E22`, `E01`, `E16` and `E19`, moved and held lines left out, and for each invariant in scope, which `contracts/numbered-lines.toml` lists beside the lines so that one left out fails too (proposed), it names a passing test or a signed review (gate `QG-003`); it runs from the installed packages and reads nothing outside the product's folder (`pyforge-pipeline-workbench:AD-56`); the list gives for each epic how many numbered lines the PRD holds for this release, and a line that was left out together with its test makes the command exit with another code; because the count can be left short too, a signed record in `evidence/<commit>/reviews/` of the product's folder, on which `pixi run check-record` exits 0, says that somebody who built none of the release compared the list with the PRD, line by line, and the register with the risk register of the test design; `pixi run test 178.11`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, sections E22, E01, E16 and E19, the numbered lines
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-56`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-003`, section Test Coverage Plan, P1-025, and Appendix A, *Tagging*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, sections Run: E22, Run: E01, Run: E16 and Run: E19

## Notes

- Unknown: The operator says who compares the list of numbered lines with the PRD, line by line, and the risk register with the test design, and commits the record.
- 174.1, *The product's folder builds, installs and tests its own packages*, sets the marker by which a test names its line.
- It comes after every Story that builds a numbered line. 177.10, *A week of the reference project's runs stands beside the project's own count*, and 176.23, *People say what the service did not check of a reported run*, hold none, so this Story does not wait for them; 178.14 does. If `E19` moves to Watch, it moves to Epic 176 with its line.
