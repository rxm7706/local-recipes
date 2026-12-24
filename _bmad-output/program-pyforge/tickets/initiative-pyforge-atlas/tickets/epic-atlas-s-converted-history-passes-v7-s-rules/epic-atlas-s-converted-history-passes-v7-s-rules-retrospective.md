---
epic: epic-atlas-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: atlas Epic 58, atlas's converted history passes v7's rules

## Epic summary

- Tickets: Stories 58.1 and 58.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared. The epic file has no `## Done when`; the criteria are its `## Requirements` line (`epic-atlas-s-converted-history-passes-v7-s-rules.md:46`) and the Description's reading that each line, entry and plan is rewritten until `spec_lint.py` and `tickets.py trace` report nothing (`:18`).
- Sources checked: the epic file and `tickets/tickets.toml`; both Story files and both plans; the atlas initiative ticket, its capabilities companion, `.memlog.md` and `deferred-work-ledger.md`; `archive-v6/epics.md` (Stories 58.1 and 58.2); Doctor's `spec_lint.py` and `sources/spec_lint.py`. The epic has no `.memlog.md`.
- Commits: every commit the two plans cite for the build (for example `17e15e86e0`) is absent from this repository, whose history starts at the reset snapshot `ca9c1759` of 2026-12-20. The only later commit that touches the epic folder is `6b1a9241`, which re-points the linter's path.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the requirement copies of done epics went stale, and the linter's skip hides it.** In atlas's epic files, 85 of 126 `## Requirements` lines that repeat an initiative id differ in words from the initiative's line, in 32 epics (compared on 2026-12-24 at `dab3ff93`, arrows and the final full stop ignored). The linter skips a file whose status is `done` or `dropped` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py:309-314`). On scratch copies of the 57 atlas epic files with the `status:` line removed it reports 90 findings in 32 files, all `ears-missing-pattern`. Proposed: a Doctor source reports an epic's copy that differs from its parent's line, and a rewrite of a parent line re-renders the copies in the same change.
2. **Automated check: retired capabilities were rewritten as obligations.** 23 decisions on the initiative's `.memlog.md` (from `:1387`) answer the separate review's findings L1 and L2. 20 of them put back a retirement mark (16 "(retired, never built)", four "(retired 2026-09-09)"), one put back a dropped condition (`ATLAS-CAP-48`), one took back a clause that claimed more than the intent (`ATLAS-CAP-16`), and one rewords a Constraint. The linter passed the lines before and after. Proposed: a check that a capability line carries a retirement mark whenever its companion section does.
3. **Automated check: a `done` plan can hold no review record.** Neither plan has a `## Review` section or a verdict. Each says only that "Review findings L1 to L6" were folded (58.1's plan `:181`, 58.2's plan `:151`). The substance of L1, L2 and L6 can be traced through the memlog and the epic's Notes (`:55`); I found no record of L3 to L5 in the plans, the memlog or the epic file. Proposed: `tickets.py mark ... done` refuses a plan with no `## Review` section that lists each finding and states the verdict.
4. **Automated check: a record was kept off the memlog to keep a test green.** 58.2's plan (`:225`) says the operator's `Dropped:` and `Parked:` lines got no memlog entry, because a decision entry with no requirement-line change after it turns scribe's `test_spec_not_behind_memlog.py` red. Proposed: that test ignores an entry marked as bookkeeping, so a ruling on a Notes line reaches the memlog.
5. **Reviewer guidance: a red that a rerun clears gets a ledger row.** `test_every_grounded_page_renders_rows_on_the_fixture_data_root` failed once with `ERR_CONNECTION_REFUSED` and passed before and after (58.1's plan `:172`, 58.2's plan `:195`). The atlas ledger holds no row that names the test; `DW-14-3-1`, the nearest row, reads resolved since 2026-11-29. Proposed: the rule goes into `docs/reference/agent-brief-template.md`.
6. **Automated check: the converter cut `verify` at 400 characters.** `scripts/bmad_v7_convert.py:701-702` does it, and entry 2's `verify` ends "both halves of atlas's suit" (`tickets/tickets.toml:22`). Here only the end of the suite clause was lost. The same cut removed a whole clause elsewhere (see steward Epic 166's retrospective).

The epic file has no `status:` key although both Stories are `done`. Steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

- The atlas dashboard's end-to-end server failed once to accept a connection (item 5); the cause was not found.

## Verdict

`accepted-with-open-items`. The requirement holds on what the two checkers read. Measured on 2026-12-24 at `dab3ff93`: Doctor's packaged linter over the 61 files `store.lint_tickets` hands for atlas checks 7 and reports 0 findings; `tickets.py trace` declares 151 ids, none uncovered, no dangling cover, no covers drift, `clean: true`. The operator's ruled lines carry the rest: 38 ids on the initiative's `Dropped:` line (`initiative-pyforge-atlas.md:293`) and three on Epic 10's `Parked:` line. The companion holds 73 sections for the ticket's 73 capability lines.

What a closure check has to weigh:

- Whether "converted history passes v7's rules" reaches the 85 stale copies in done epics (item 1). By the Story's own measure, the linter over Doctor's files, it does not.
- The epic's requirement line (`:46`) differs from the line of the same id in its owner, steward's initiative (`initiative-pyforge-steward.md:329`): it narrows the scope to atlas and drops "clearing no finding by baseline". Atlas's initiative holds no `STEWRD-CAP-200` line.
- No test holds that a rewritten line kept its meaning (item 2). A sample read against the PRD's `FR-n` text and the companion is the evidence available.
- The review's verdict is not recorded (item 3).
- Not re-run here: both atlas suites (the plans record exit 0), and `tickets.py status` counts against the Story's start.

Open deferred rows that name the epic: none found in any initiative's ledger.

## Assumptions

- The scope is this epic alone.
- With no `## Done when`, the `## Requirements` line and the Description's reading of it were taken as the declared criteria.
- `tickets.py trace` and Doctor's packaged `spec_lint.py` were run directly, as read-only measurements of the criteria, not as the gate. No gate and no suite ran.
- The scratch measurement in item 1 removes only the `status:` line; it says what the linter would report, not that those files are in its scope today.
