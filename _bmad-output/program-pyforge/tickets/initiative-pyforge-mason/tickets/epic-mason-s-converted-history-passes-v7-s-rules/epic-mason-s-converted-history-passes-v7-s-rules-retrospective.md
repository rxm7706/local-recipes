---
epic: epic-mason-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: mason Epic 52, mason's converted history passes v7's rules

## Epic summary

- Tickets: Stories 52.1 and 52.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared. The epic file has no `## Done when`; the criteria are its `## Requirements` line (`epic-mason-s-converted-history-passes-v7-s-rules.md:46`) and the Description's reading that each line, entry and plan is rewritten until `spec_lint.py` and `tickets.py trace` report nothing (`:18`).
- Sources checked: the epic file and `tickets/tickets.toml`; both plans; the mason initiative ticket, its capabilities companion, `.memlog.md` and `deferred-work-ledger.md`; `archive-v6/epics.md` (Stories 52.1 and 52.2); Doctor's `spec_lint.py` and `sources/one_chain.py`. The epic has no `.memlog.md`.
- Commits: the commits the two plans cite for the build (for example `69b78f86cc`, `8863f991bd`, `797b4c4e52`) are not in this repository, whose history starts at the reset snapshot `ca9c1759` of 2026-12-20.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the requirement copies of done epics went stale, and the linter's skip hides it.** In mason's epic files, 96 of 126 `## Requirements` lines that repeat an initiative id differ in words from the initiative's line, in 29 epics (compared on 2026-12-24 at `dab3ff93`, arrows and the final full stop ignored). The linter skips a file whose status is `done` or `dropped` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py:309-314`). On scratch copies of the 52 mason epic files with the `status:` line removed it reports 103 findings in 32 files, all `ears-missing-pattern`. Proposed: a Doctor source reports an epic's copy that differs from its parent's line, and a rewrite of a parent line re-renders the copies in the same change.
2. **Automated check: a `done` plan can hold no review record.** Neither plan has a `## Review` section or a verdict. The one trace of the separate review is a low finding on `MASON-CAP-23` (52.1's plan `:149`; the initiative's `.memlog.md:1210`). Whether that was its only finding, and what it decided, is not recorded. Proposed: `tickets.py mark ... done` refuses a plan with no `## Review` section that lists each finding and states the verdict.
3. **Brief: a rewrite that moves text lands with the readers of that text.** 52.1 moved each capability's intent and success text into a companion while one of Doctor's readers still read the line, so `fr-arrow-no-title-overlap` rose from 4 to 25 requirements (52.1's plan `:164-167`). The reader now takes the companion's text (`sources/one_chain.py:679-685`), and on 2026-12-24 the warning names `FR-24` and `FR-28` only, as at the start. Proposed: a brief that splits work into lanes puts a reader's change before the data move it depends on.
4. **Automated check: a cover restored on a done Story raises a warning that nothing can clear.** 52.2 restored covers on 54 entries and 13 epics (its plan `:145`). Doctor's `capability-effect` asks each covering Story for a `Surface:` line, which the converted done plans do not carry; on 2026-12-24 it reports 17 `no-surface-line` warnings for mason (not split here between this rewrite and older causes). Proposed: the source treats a Story converted as `done` as out of that rule, or one Story adds the lines.

The epic file has no `status:` key although both Stories are `done`. Steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

None.

## Verdict

`accepted-with-open-items`. The requirement holds on what the two checkers read. Measured on 2026-12-24 at `dab3ff93`: Doctor's packaged linter over the 56 files `store.lint_tickets` hands for mason checks 6 and reports 0 findings; `tickets.py trace` declares 101 ids, none uncovered, nothing parked or dropped, `clean: true`. The companion holds 37 sections for the ticket's 37 capability lines.

What a closure check has to weigh:

- Whether "converted history passes v7's rules" reaches the 96 stale copies in done epics (item 1). By the Story's own measure, the linter over Doctor's files, it does not.
- The epic's requirement line (`:46`) differs from the line of the same id in its owner, steward's initiative (`initiative-pyforge-steward.md:329`): it narrows the scope to mason and drops "clearing no finding by baseline". Mason's initiative holds no `STEWRD-CAP-200` line.
- The review's verdict is not recorded (item 2).
- No test holds that a rewritten line kept its meaning; a sample read against the PRD's `FR-n` text and the companion is the evidence available.
- 52.2's covers rest on the archived v6 `FR/AD` lines and on operator ruling (ds) for `MASON-CAP-9` to `MASON-CAP-13` (its plan `:82-86`). I did not re-read each cited line.
- Not re-run here: both mason suites (52.1's plan records exit 0), and `tickets.py status` counts against the Story's start.

Open deferred rows that name the epic: none found in any initiative's ledger.

## Assumptions

- The scope is this epic alone.
- With no `## Done when`, the `## Requirements` line and the Description's reading of it were taken as the declared criteria.
- `tickets.py trace`, Doctor's packaged `spec_lint.py` and the two Doctor sources named above were run directly, as read-only measurements, not as the gate. No gate and no suite ran.
- The scratch measurement in item 1 removes only the `status:` line; it says what the linter would report, not that those files are in its scope today.
