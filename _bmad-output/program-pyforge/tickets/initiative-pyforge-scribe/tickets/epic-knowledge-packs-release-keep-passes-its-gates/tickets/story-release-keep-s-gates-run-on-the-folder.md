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

The gates of the test design run as lanes of the folder: the gate over lines and invariants, a fixture for every code, branch coverage, the three systems, the sandbox over every command of Keep, the check of signed records, the supply checks and the two scans. The gates read only files of the folder and, for a record, the git history of that file: `gates/lines.toml`, `gates/risks.toml`, `gates/waivers.toml` and the records under `gates/records/`. This Story lays them, copying the numbered lines of `E01` to `E07`, the invariants and the test design's risk register with the release of each, and checks that each test carries the markers of the test design, adding any that is missing. It makes the release workflow's publish job wait on `pixi run gate-release`, the three systems and the sandbox.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The line gate fails when a numbered line of `E01` to `E07` or an invariant in scope has no passing test and no signed record, shown with one test removed; it also fails on a test whose `covers` marker names a line its list does not hold, shown with one line removed from `gates/lines.toml`; a code of the closed list with no fixture fails, shown with one fixture removed; branch coverage of `check`, `readers` and `versions` is 95 percent or more and the lane fails below it; the lanes run as jobs on Linux, macOS and Windows on the oldest and newest Python, and `gh pr checks` on the Story's pull request exits 0 and lists each of those jobs and the sandbox job by name as pass; the sandbox gate runs every command of Keep, each of which ends as it does outside the sandbox, and fails on any attempt to reach the network or to start a process, shown failing on a planted command that opens a socket and on one that starts a process; a skipped test with no written reason fails; one command of the folder, `pixi run gate`, runs on one system what one machine can run of these gates and exits 0 only when all of that passes; it reads the risks of release Keep alone, and a risk is open while a test or a record that its entry names is missing or fails; it fails on an open risk of score 9, on an open risk of score 6 with no unexpired waiver of the operator's, and on a waiver with no reason, owner or expiry or past its expiry, each shown with a fixture; a risk of a later release with no test does not fail it; the entry of R-13 names the three records of Story 62.3, and the entry of R-02 names the golden tests alone, the rehearsal's record being checked at publication (Story 70.3). `gates/lines.toml` holds the invariants in scope, which are 1, the first half of 2, 4 to 10 and 12 to 18. It names the PRD's version; the Story compares its lines with the PRD's numbered lines of `E01` to `E07`, and `gates/risks.toml` with the test design's risk register, by command, and the result file records both comparisons with no difference. The entry of R-18 names the tests of Story 56.4's script alone, the reviewer and the tag rule being checked at publication. A record with `commit`, `date`, `by` or `result` missing, or with a `result` other than `pass`, fails the gate, shown with a fixture, and so does a missing record of Story 61.3 or 62.3. So does a signed record whose last commit is not authored by the maintainer the folder's `pyproject.toml` names, shown with a fixture, and a missing trial record of Story 69.3, 69.4 or 69.5. The sdist's contents are listed, and a file from outside the folder fails. `--help` of each command of Keep names every flag it takes and its exit codes, and each command that needs a config exits 2 with `config-missing` without one, a fixture each. `pixi run gate-release` runs the same gates and also fails where `gates/records/rehearsal.md` is missing or its `result` is not `pass`, where a signed record's `commit` is no ancestor of the commit being released, or a file under `src/` or a dependency the package names differs between the two, with no unexpired waiver that names the record, where `bandit` over `src/` reports a finding of medium severity or higher and where `pip-audit` reports a known vulnerability with no waiver; each is shown with a fixture, but for the two scans, each shown failing once on a planted finding, the command and its exit value in the result file. The release workflow's publish job needs a job that runs it, for a tag alone, and the jobs of the three systems and of the sandbox; the script of Story 56.4 is extended to check those needs and exits 0 on the real workflow. The workflows that run these gates check out the whole history. Each command of Keep, given `--version`, prints the one line. `check` on a generated lock of 5 MB ends in under 5 seconds on the slowest runner of the matrix.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-release-keep-passes-its-gates/epic-knowledge-packs-release-keep-passes-its-gates.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions of the first release, `knowledge-packs:AD-3`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md

## Notes

- The three-system runs are the pull request's own checks; no person confirms them beyond the command in the Verify line.
- Build it with `marshal factory dispatch pyforge-scribe 70.1 --hold-landing`. The session commits and does not push; the landing opens a draft pull request, on which the product's workflow runs. The lead reads the runs with `gh pr checks`, writes their address into the result file and merges.
