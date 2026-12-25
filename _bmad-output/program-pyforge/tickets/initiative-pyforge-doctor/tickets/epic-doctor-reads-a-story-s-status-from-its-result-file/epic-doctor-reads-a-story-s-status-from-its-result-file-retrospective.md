---
epic: epic-doctor-reads-a-story-s-status-from-its-result-file
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 88, Doctor reads a Story's status from its result file

## Epic summary

- Tickets: 88.1 and 88.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (DOCTOR-CAP-115, DOCTOR-REQ-44) and `## Done when`.
- Commits: `d5f3d15a` to `0373a6be` for 88.1, `79ff00f5` to `5dc1903e` for 88.2, `20023342` marks both done. `d5f3d15a`, `b3a1ef6b`, `5dc1903e` and `20023342` are ancestors of `1158e2b1` (pull request 20).
- Sources checked: the epic file and its memlog; `tickets.toml`; both Story files and result files with their `## Review` sections; the untracked review reports (one round on 88.1, four on 88.2); the Dream entry of 2026-12-24; the initiative's requirement lines and deferred-work ledger.
- Measured in this run at `afcaa060`: core's ticket tree joins 38 Stories to a result file, and `ledger.plan_statuses_at` returned the same status and path for each of the 38, on the working tree and on `HEAD`.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a BMAD upgrade that renames what a build writes lists the readers of the old name.** Since v7.3.0 a build of a Story with no plan ends in a result file, and Doctor's reader in git history matched plan files alone, so a gate in CI saw no result-only Story (the Dream entry of 2026-12-24, "A Story whose status sits in a result file is a Story the ledger checks cannot see"). Scribe Epic 49 had the same cause in `AGENTS.md`. Proposed: the upgrade's rehearsal names each file a new version writes under another name, and each reader of the old one.
2. **Reviewer guidance: the record rules of this effort are not standing rules.** Story 88.2 failed three reviews on sentences of its record and passed the fourth; the first review found the code sound (88.2 result file lines 102 to 120). The steward Dream's entry "How the rest of the v7.3.0 effort is built" lets the lead close a wording-only failure and limits a result file to commands and output, and the lead reads it as covering that effort alone. `docs/reference/agent-brief-template.md` holds neither rule. Proposed: put to the operator whether the template carries them.
3. **Automated check or brief rule: each clause of a `verify` line is shown red before the Story is minted.** 88.2's line asked that a result file at `built` or `blocked` is not linted as a spec. That held before the Story, so no test of it could fail on the head (88.2 result file lines 20 and 27).
4. **Automated check: the live ticket-trace test times out on the ticket store under load.** `pyforge-doctor-live-test` was not green when 88.2 recorded it: in five of six runs of its main step one test failed, `timed out waiting for ticket store` (88.2 result file line 75). Doctor's deferred-work ledger has no line with "ticket store". Proposed: a row for it, then the test is serialized or the source runs fewer ticket scripts at once. The other failure of that task, the CPU budget test, has rows (`DW-doctor-83-8-7`, `DW-doctor-83-5-5`).

No line of `AGENTS.md` was found stale by this epic's own work, and none is proposed for it.

## Optional code follow-ups

- The `ledger-regression`, `ledger-direction` and `marshal-durability` messages say "plan" for either file, and the `home-path-citations-check` task description says "a plan at done" (88.1 result file line 27).
- A run by hand of the packaged linter over a folder lints a finished result-only Story; the `spec-lint` source does not run it that way (88.2 result file line 40).

## Verdict

`accepted-with-open-items`.

- `Done when` 1, both Stories done: holds.
- `Done when` 2, the reader returns each result-only Story: holds by this run's measure above. That the live test fails on the former reader rests on 88.1's result file and its review; it was not rerun here.
- `Done when` 3, `spec-lint` exits 0 on the live tree and skips a done result-only Story: rests on 88.2's result file line 23 and its first review. Not rerun here.

What a closure check has to weigh:

- Neither result file of this epic records a whole green run of `pyforge-doctor-live-test`, and this run made none. Story 89.3's result file records three at `d0845972`, which holds 88.1's commits and not 88.2's.
- The epic file's Description (line 17) says `ledger-direction` returned nothing for a result-only Story. 88.1's review found it returned `done-but-unmerged` warnings (88.1 result file lines 20 and 36). The message of `d5f3d15a` says the same and stays.
- 88.2's fourth review left two wordings of its record uncorrected (88.2 result file line 120).
- Doctor's PRD still says `spec-lint` passes every ticket file whatever its status (`prd-pyforge-doctor-2026-07-25.md` lines 1101 and 1880), which 88.2 made untrue for a finished result-only Story; 88.2 recorded the lines as left.
- The epic file carries no `status` key, though both its tickets read `done`.
- The two requirement copies in the epic file read as the initiative ticket's lines do. The id map marks DOCTOR-CAP-115 `(shipped 2026-12-24)`. No deferred row of this epic was found in Doctor's ledger.

## Assumptions

- The scope is the epic alone.
- No gate, test suite or `spec-lint` run was made; the one measure is the read-only call named above, with this worktree's `pyforge-guild` interpreter.
- The review reports are untracked files; their findings are cited as the result files record them.
