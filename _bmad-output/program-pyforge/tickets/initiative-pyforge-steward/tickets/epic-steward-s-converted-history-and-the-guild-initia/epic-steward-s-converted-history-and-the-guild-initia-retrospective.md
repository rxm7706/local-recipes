---
epic: epic-steward-s-converted-history-and-the-guild-initia
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 166, steward's and the guild initiative's converted history pass v7's rules

## Epic summary

- Tickets: Stories 166.1 to 166.5, all `done` (`tickets.py status` on the epic folder: total 5, done 5). No `built` row and no pending ticket.
- Criteria: declared. `## Requirements` (`STEWRD-CAP-194`, `-195`, `-200`, `STEWRD-REQ-73`) and `## Done when`: every Story done and the three capabilities hold (`epic-steward-s-converted-history-and-the-guild-initia.md:40-42`).
- Sources checked: the epic file and `tickets/tickets.toml`; the five plans (the two long rewrite plans by their Result, batch, check and review sections, not line by line); Story 166.2's Story file; the steward and guild initiative tickets; steward's `deferred-work-ledger.md`; `archive-v6/epics.md` (Stories 166.1 to 166.4); `scripts/bmad_v7_convert.py`; `test_guild_covers_name_enforcing_work.py` (by name); Doctor's `spec_lint.py`. The epic has no `.memlog.md`.
- Commits: the commits the plans cite for the build (for example `4f880fd2fe`, `14bb538b34`, `46894a6ed6`) are not in this repository, whose history starts at the reset snapshot `ca9c1759` of 2026-12-20.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: the converter cut a test out of an acceptance criterion.** `scripts/bmad_v7_convert.py:701-702` cuts an entry's `verify` at 400 characters; 335 of the estate's 2,380 entries are exactly 400 long. Story 166.2's `verify` stops at "a plan that gained, lost or ch" (`tickets/tickets.toml:22`). The archived line goes on: "a test fails on a plan that gained, lost or changed one" (`archive-v6/epics.md:12211`). The refined Story file asks only that `baseline_revision` stay unchanged (its Requirements, line 45), and I found no test of that kind in steward's or Doctor's tests. Story 166.4 restored entries 3 and 4 word for word (its plan `:152`); entries 1 and 2 stayed cut. Proposed: a check compares each 400-character `verify` with the archived `Then` line, and the cut ones are restored or ruled away.
2. **Automated check: a row that waits on a Story is never woken.** 166.5 left 13 rows of epics 164 and 165 waiting "for the rewrite Stories" (its plan `:159-160`). Those Stories are done, all 13 still read `status: open`, and none carries a dated reason in the ledger; three are medium (`DW-steward-164-4-5` at `:9726`, `DW-steward-165-7` at `:10797`, `DW-steward-165-1` at `:10928`). Proposed: a waiting row names the Story it waits on in a field, and `deferred-work-check` reports the row once that Story is `done`.
3. **Automated check: the requirement copies of done epics went stale, and the linter's skip hides it.** In steward's epic files, 358 of 555 `## Requirements` lines that repeat an initiative id differ in words from the initiative's line, in 117 epics (compared on 2026-12-24 at `dab3ff93`, arrows and the final full stop ignored). The linter skips a `done` or `dropped` file (`pyforge/doctor/bmad_spec_lint/spec_lint.py:309-314`). On scratch copies of the 173 steward epic files with the `status:` line removed it reports 383 findings in 116 files (381 `ears-missing-pattern`, two `ste-vague-qualifier`). The guild's 22 copies match. Proposed: a Doctor source reports an epic's copy that differs from its parent's line, and a rewrite of a parent line re-renders the copies in the same change.
4. **Automated check: a `done` plan can hold no review verdict.** No plan of 166.1 to 166.4 states a review verdict; 166.1, 166.2 and 166.4 name findings they answered. 166.5 records "CHANGES: 2 medium, 6 low" and the answers (its plan `:180-189`), and no later verdict. Proposed: `tickets.py mark ... done` refuses a plan with no `## Review` section whose last verdict is a pass.
5. **Reviewer guidance: a red that a rerun clears gets a ledger row.** `test_preflight_concurrency.py`'s two-second timing test failed once during 166.2's checks and passed alone (its plan `:130`); steward's ledger holds no row that names it.
6. **Automated check: a cover restored on a done Story raises a warning that nothing can clear.** 166.4's covers left Doctor's `capability-effect` warning `no-surface-line` for 22 guild ids, because done plans carry no `Surface:` line (its plan `:162-166`). Proposed: the source treats a Story converted or recorded as `done` as out of that rule.

The epic file has no `status:` key although all five Stories are `done`. Steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

- Two of the 13 waiting rows look finished: `DW-steward-164-10-20` (60 lint findings on the guild ticket; Doctor's linter now reports 0) and `DW-steward-165-1` (`release-cadence.md` steps 2 to 4 now give v7 commands, `:24-67`). I did not judge the other 11.

## Verdict

`accepted-with-open-items`. Measured on 2026-12-24 at `dab3ff93`:

- `STEWRD-CAP-194`: the program tree holds nine initiatives, and `scripts/bmad_v7_convert.py` is tracked. Holds.
- `STEWRD-CAP-195`: all 1,001 capability lines of the nine initiative tickets are named in `docs/foundry/capability-id-map.yaml`. Holds, as far as a name lookup shows.
- `STEWRD-CAP-200`: Doctor's packaged linter reports 0 findings on the files it reads for steward (198 handed, 29 checked) and for the guild (5 of 5). `tickets.py trace` is `clean: true` for both (350 and 30 ids; `STEWRD-REQ-74` and eight guild ids are on ruled `Parked:` or `Dropped:` lines). Holds on what the checkers read.

What a closure check has to weigh:

- Whether "every converted plan, entry and requirement line passes v7's own rules" reaches the done epics' copies (item 3). On the checkers' own reading it does; read literally it does not, and no ruling I found decides it.
- The baseline test of Story 166.2's archived criterion was not built (item 1).
- 166.5's `verify` says no row of epics 164 and 165 reads `open` without a written reason; 13 do (item 2). The plan's own first criterion exempted them while they waited, and the wait is over.
- Story 166.4's `verify` says each of the 30 guild ids is covered by a ticket; eight are parked or dropped instead, by rulings (dx) and (dy) (its plan `:127-129`).
- The review verdicts are not recorded (item 4).
- Left to the operator, and still listed on steward's initiative: whether the guild's rewrite is steward's (`initiative-pyforge-steward.md:653`; the epic file `:26`), the reading of `baseline_revision` (`:655`), and the open question on covers across initiatives (`:663`), whose guild half ruling (dx) answered.
- The epic's HARD boundary "not in the execution pull request ... through the v7 dispatch" (`:19`) was replaced for these Stories by ruling (dg), one pull request built by subagent lanes (`docs/dreams/pyforge-steward.md`, the rulings of 2026-12-18).
- The epic's four requirement lines match steward's initiative.
- Not re-run here: both steward suites (the plans record exit 0).

Open deferred rows that name Epic 166 as their source: none found. The 13 waiting rows belong to epics 164 and 165.

## Assumptions

- The scope is this epic alone.
- `STEWRD-REQ-73` is in the epic's covers and repeats `STEWRD-CAP-200`, so it was judged with it.
- `tickets.py trace` and Doctor's packaged `spec_lint.py` were run directly, as read-only measurements, not as the gate. No gate and no suite ran.
- The scratch measurement in item 3 removes only the `status:` line; it says what the linter would report, not that those files are in its scope today.
