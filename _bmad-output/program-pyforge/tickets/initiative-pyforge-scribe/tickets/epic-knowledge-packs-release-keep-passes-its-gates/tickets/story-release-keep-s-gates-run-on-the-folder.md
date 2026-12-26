---
id: 1
type: story
title: "Release Keep's gates run on the folder"
parent: epic-knowledge-packs-release-keep-passes-its-gates
covers: [KNWPCK-CAP-1]
invariants: [INV-1, INV-4, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: ["62.2", "60.5", "60.6", "56.4", "61.3", "62.3"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Release Keep's gates run on the folder

## Description

The gates of the test design run as lanes of the folder: the gate over lines and invariants, a fixture for every code, branch coverage, the three systems, the sandbox over every command of Keep, the check of signed records and the supply checks. The gates read only files of the folder: `gates/lines.toml`, `gates/risks.toml`, `gates/waivers.toml` and the records under `gates/records/`. This Story lays them, copying the numbered lines of `E01` to `E07`, the invariants and the test design's risk register with the release of each, and names in each test the line or invariant that it covers. It adds `pixi run gate-release` to the release workflow before the publish job.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The line gate fails when a numbered line of `E01` to `E07` or an invariant in scope has no passing test and no signed record, shown with one test removed; a code of the closed list with no fixture fails, shown with one fixture removed; branch coverage of `check`, `readers` and `versions` is 95 percent or more and the lane fails below it; the lanes run on Linux, macOS and Windows on the oldest and newest Python, and `gh pr checks` on the Story's pull request exits 0; the sandbox gate runs every command of Keep, each of which ends as it does outside the sandbox, and fails on any attempt to reach the network or to start a process; a skipped test with no written reason fails; one command of the folder, `pixi run gate`, runs these gates and exits 0 only when all pass; it reads the risks of release Keep alone, and a risk is open while a test or a record that its entry names is missing or fails; it fails on an open risk of score 9, on an open risk of score 6 with no unexpired waiver of the operator's, and on a waiver with no reason, owner or expiry or past its expiry, each shown with a fixture; a risk of a later release with no test does not fail it; the entry of R-13 names the three records of Story 62.3, and the entry of R-02 names the golden tests alone, the rehearsal's record being checked at publication (Story 70.3). `gates/lines.toml` holds the invariants in scope, which are 1, the first half of 2, 4 to 10 and 12 to 18. A record with `commit`, `date`, `by` or `result` missing, or with a `result` other than `pass`, fails the gate, shown with a fixture, and so does a missing record of Story 61.3 or 62.3. The sdist's contents are listed, and a file from outside the folder fails. `--help` of each command of Keep names every flag it takes and its exit codes, and each command that needs a config exits 2 with `config-missing` without one, a fixture each. `pixi run gate-release` runs the same gates and also fails where `gates/records/rehearsal.md` is missing or its `result` is not `pass`, shown with a fixture each; the release workflow runs it before its publish job. Each command of Keep, given `--version`, prints the one line. `check` on a generated lock of 5 MB ends in under 5 seconds on the slowest runner of the matrix.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-release-keep-passes-its-gates/epic-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The three-system runs are the pull request's own checks; no person confirms them beyond the command in the Verify line.
- Build it with `marshal factory dispatch pyforge-scribe 70.1 --hold-landing`. The session commits and does not push; the landing opens a draft pull request, on which the product's workflow runs. The lead reads the runs with `gh pr checks`, writes their address into the result file and merges.
