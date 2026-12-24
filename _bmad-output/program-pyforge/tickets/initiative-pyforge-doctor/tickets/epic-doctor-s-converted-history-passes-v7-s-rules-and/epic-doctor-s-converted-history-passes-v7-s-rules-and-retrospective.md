---
epic: epic-doctor-s-converted-history-passes-v7-s-rules-and
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 84, the converted history passes v7's rules and the two checks become gates

## Epic summary

- Tickets: seven Stories, 84.1 to 84.7, all `done` (`tickets.py status` on the epic folder: total 7, done 7). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` and `## Done when` (every Story done; DOCTOR-CAP-105, -106 and -107 hold).
- The eighteen rewrite Stories the two gates waited on read `done` today (`tickets.py status` on steward 166, marshal 140, herald 75, scribe 45, atlas 58, mason 52 and warden 39, with doctor's own 84.1 and 84.2).
- The gates are wired: `ticket-trace` and `spec-lint` are rows of `detectors-ci` (`scripts/detectors.py:388` and `:389`) and blocking steps with `--fail-unevaluable` (`.github/workflows/detectors.yml:363` and `:366`). Doctor's data folder holds no trace baseline.
- Sources checked: the epic file and its `.memlog.md`; `tickets/tickets.toml`; the Result sections of the seven plans; the initiative ticket's requirement and open-question lines; the initiative memlog by search; the deferred-work ledger's `DW-doctor-83-*` rows. Commits the plans cite predate the 2026-12-20 history reset and were not read. No detector and no suite was run.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a triage Story's end condition is run again when what it waited for has happened.** Story 84.5's verify says no row from Epic 83 reads `status: open` without a written reason. It left six rows "for after the rewrite". The rewrite is done, and all six still read `open` with no `verified:` line: `DW-doctor-83-13`, `-4-2` (medium), `-4-4`, `-4-8`, `-6-2` and `-6-3`. `-6-3` is out of date: the two plans it names carry `flag-exempt: detector-or-gate` on line 4. Proposed: the condition is written as a command in the Story, and the closure of a rewrite epic runs it.
2. **Automated check: a Story cannot read `done` with an unanswered "Not met" line.** The Results of Stories 84.3 and 84.4 each say "Not met on this branch": the count at zero and the eighteen rewrite Stories `done`, both left for the lead to verify after the other lanes merged. I found no line that records that verification. The Story's own stop clause was read as holding the merge and not the build, on the lead's instruction (the Story file of 84.3, its Decision of 2026-12-19). Proposed: the plan gains the two exit codes at landing, and `tickets.py mark ... done` or `story-status-check` reports a "Not met" line with nothing after it.
3. **Reviewer guidance: a rewritten requirement line is compared clause by clause with its former text.** The linter passes a line that keeps half of what it replaced. The separate review of Story 84.1 found DOCTOR-CAP-59 stating only the first of its two intents and DOCTOR-CAP-33 misplacing a retirement (the plan's "Revision after the separate review"). Proposed: the brief of a rewrite Story asks the reviewer to place every clause of the former line in the new line or in the companion.
4. **Brief: a Story that "takes the answer that stands" needs the question asked first.** The epic's HARD boundaries leave to the operator what ruling (am) asks of `spec-lint` beyond the linter's own reach, and Stories 84.1 and 84.4 were to take the answer standing when built. The initiative ticket's open-question line still reads that none of these questions was asked (`initiative-pyforge-doctor.md:257`). Proposed: the lead asks an open operator question before the Story that depends on it is released.
5. **Automated check: a `done` plan says how it was reviewed.** Stories 84.1, 84.5 and 84.6 record their reviews. The plan of 84.2 records none, those of 84.3 and 84.4 cite a review finding ("the review's L5") without a verdict, and that of 84.7 names a review round 1 without its outcome.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- The packaged linter reads a ticket's status from a plan only. Doctor Epic 88 (Story 88.2) carries it.

## Verdict

`accepted-with-open-items`. All seven Stories are `done`, and the wiring DOCTOR-CAP-107 asks for is in the tree. The copies of DOCTOR-CAP-105 to -108 and DOCTOR-REQ-40 in the epic file match the initiative ticket's lines.

A closure check has to weigh:

- **DOCTOR-CAP-106 says the gate runs upstream's `spec_lint.py`.** Since Epic 87 the source runs Doctor's packaged copy, byte for byte BMAD-METHOD v7.2.1's, because v7.3.0 ships no linter (Story 87.1's Result). The line is still true of whose code runs and no longer true of where it comes from; DOCTOR-CAP-114 says that. The companion section of DOCTOR-CAP-106 carries the same wording. The closer either records this reading or has `bmad-agent-po` amend the line before the epic closes.
- **The counts were not run here.** Whether `ticket-trace` and `spec-lint` exit 0 today is unmeasured in this pass. The check should run both and read the exit codes.
- **Six open rows without a reason** (item 1), one of them medium.
- **The operator question** of item 4 is open. Closing the epic accepts the plan's reading of which files `spec-lint` counts.
- **`STEWRD-CAP-200`.** The epic file's line reads "this Epic shall rewrite doctor's converted history until it passes v7's rules". Steward's own line (`initiative-pyforge-steward.md:329`) is wider and adds "clearing no finding by baseline". `Done when` does not name STEWRD-CAP-200, DOCTOR-CAP-108 or DOCTOR-REQ-40.
- **The epic file has no `status` key.**

## Assumptions

- The scope is the epic alone; the eighteen rewrite Stories were read for their status only.
- Counts and exit codes quoted in the plans are the builders' and were not re-measured.
- The EGM drift stage of the skill applies to `pyforge-marshal` only and was skipped.
