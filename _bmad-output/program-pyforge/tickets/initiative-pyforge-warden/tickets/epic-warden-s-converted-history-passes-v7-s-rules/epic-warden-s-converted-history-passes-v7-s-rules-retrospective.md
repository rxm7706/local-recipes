---
epic: epic-warden-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: warden Epic 39, warden's converted history passes v7's rules

## Epic summary

- Tickets: Stories 39.1 and 39.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared. The epic file has no `## Done when`; the criteria are its `## Requirements` line (`epic-warden-s-converted-history-passes-v7-s-rules.md:48`) and the Description's reading that each line, entry and plan is rewritten until `spec_lint.py` and `tickets.py trace` report nothing (`:18`).
- Sources checked: the epic file and `tickets/tickets.toml`; both plans; the warden initiative ticket, its capabilities companion and `deferred-work-ledger.md`; `archive-v6/epics.md` (Stories 39.1 and 39.2); Doctor's `spec_lint.py`. The epic has no `.memlog.md`.
- Commits: the commits the two plans cite for the build (for example `0c63a62764`, `6b7ccf585c`) are not in this repository, whose history starts at the reset snapshot `ca9c1759` of 2026-12-20.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the requirement copies of done epics went stale, and the linter's skip hides it.** In warden's epic files, 61 of 81 `## Requirements` lines that repeat an initiative id differ in words from the initiative's line, in 19 epics (compared on 2026-12-24 at `dab3ff93`, arrows and the final full stop ignored). The linter skips a file whose status is `done` or `dropped` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py:309-314`). On scratch copies of the 38 warden epic files with the `status:` line removed it reports 88 findings in 22 files (65 `ears-missing-pattern`, 23 `ste-sentence-length`). The separate review saw this (finding 5) and it was left (39.1's plan `:336`). Proposed: a Doctor source reports an epic's copy that differs from its parent's line, and a rewrite of a parent line re-renders the copies in the same change.
2. **Reviewer guidance: a review finding that is not fixed gets a ledger row at once.** The review of 39.1 passed with five low findings; three were fixed, and findings 4 (`WARDEN-REQ-44`'s restored arrow) and 5 were not (39.1's plan `:325-337`). I found no row for either in warden's ledger, and finding 4's content is not recorded beyond that phrase. Proposed: the rule goes into `docs/reference/agent-brief-template.md`.
3. **Brief: measure the lines against the word cap when the rewrite is planned.** 39.1 stopped after its first batch because 50 lines could not pass as one clause of 25 words without losing text; the operator then ruled where the text goes ((dl) and (dm), 39.1's plan `:177-184`). The line lengths could be read before the Story was released. Proposed: a rewrite Story's planning counts the lines over the cap and puts the ruling to the operator first.
4. **Reviewer guidance: compare each rewritten line with its source clause by clause.** Three of the five findings were content the 25-word line had dropped, in five lines (`WARDEN-REQ-12`, `-13`, `-17`, `-29`, `-36`; 39.1's plan `:325-334`). The linter passed all five before and after. No test holds a line's meaning.
5. **Automated check: a cover restored on a done Story raises a warning that nothing can clear.** 39.2's restored covers took Doctor's `capability-effect` `no-surface-line` warnings for warden from 2 to 17 (39.2's plan `:236-238`), and on 2026-12-24 it still reports 17. Proposed: the source treats a Story converted as `done` as out of that rule, or one Story adds the `Surface:` lines.

The epic file has no `status:` key although both Stories are `done`. Steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

None.

## Verdict

`accepted-with-open-items`. The requirement holds on what the two checkers read. Measured on 2026-12-24 at `dab3ff93`: Doctor's packaged linter over the 41 files `store.lint_tickets` hands for warden checks 2 and reports 0 findings; `tickets.py trace` declares 79 ids, none uncovered, nothing parked or dropped, `clean: true`. The companion holds 29 sections. The `fr-without-cap` title-overlap warning, which rose from 10 to 21 requirements during 39.1 (its plan `:204-206`), names 10 again.

What a closure check has to weigh:

- Whether "converted history passes v7's rules" reaches the 61 stale copies in done epics (item 1). By the Story's own measure, the linter over Doctor's files, it does not.
- The two review findings with no fix and no ledger row (item 2).
- The epic's requirement line (`:48`) differs from the line of the same id in its owner, steward's initiative (`initiative-pyforge-steward.md:329`): it narrows the scope to warden and drops "clearing no finding by baseline". Warden's initiative holds no `STEWRD-CAP-200` line.
- 12 ids rest on the PRD's "Shipped by Epic N" lines or the coverage map, not on a Story that names them; the operator accepted that in ruling (dq) (39.2's plan `:182-186`).
- 39.2's review record: its plan holds no review verdict at all.
- Not re-run here: both warden suites (39.1's and 39.2's plans record exit 0), and `tickets.py status` counts against the Story's start.

Open deferred rows that name the epic: none found in any initiative's ledger.

## Assumptions

- The scope is this epic alone.
- With no `## Done when`, the `## Requirements` line and the Description's reading of it were taken as the declared criteria.
- `tickets.py trace`, Doctor's packaged `spec_lint.py` and the Doctor sources `fr-without-cap` and `capability-effect` were run directly, as read-only measurements, not as the gate. No gate and no suite ran.
- The scratch measurement in item 1 removes only the `status:` line; it says what the linter would report, not that those files are in its scope today.
