---
epic: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 89, three guild rules hold for work built under BMAD v7

## Epic summary

- Tickets: 89.1, 89.2 and 89.3, each `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Done when` and `## Boundaries`. The epic covers no Doctor capability (`covers: []`).
- Reviews: 89.1 failed twice and passed the third; 89.2 failed on code, then on wording, and its third round passed; 89.3 failed once and passed the second.
- The exemption value 89.2's review refused for warden 40.1 is gone: that Story file carries a `flag:` block.
- Landing: 89.1 and 89.3 are in `1158e2b1` (pull request 20), 89.2 in `efb805bf` (pull request 27). `a3fd33fb` records the three in guild Stories 1.2, 3.14 and 4.15, which read `done`.
- Sources checked: the epic file and its memlog; `tickets.toml`; the three Story files and result files; the untracked review reports of each round; Doctor's deferred-work ledger; the three guild epics' status; the flag block of warden 40.1's Story file; the chain standard test's `_HISTORY` table.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a change to what a destructive tool reads compares its verdicts before and after.** 89.1 gave `scripts/worktree_sweep.py` the roster's order, and five branch names that read INSPECT read DELETE. No test held the order; the first review found it (89.1 result file line 82). `tests/scripts/test_worktree_sweep.py:227` now holds that order. Proposed: the brief template asks for the two verdict tables when a Story touches the sweep or the lists it walks.
2. **Automated check: a gate on a push judges the whole push.** The image gate added in 89.1's first fix round judged the last commit's diff, and was reverted (89.1 result file lines 147 to 151). The `changes` step still takes `HEAD~1` on a push (`.github/workflows/pyforge-station-tests.yml:278`), and no open row for that was found in Doctor's or Steward's deferred-work ledger. Proposed: a row for Steward, and a test that runs the step over a push of two commits.
3. **Planner rule: a guild entry records a Story a station built.** 89.3 was first built as guild Story 4.15, which was withdrawn (89.3 result file line 143; guild memlog line 390). `_bmad/custom/bmad-agent-po.toml` was searched for "guild" and states no such rule. Proposed: it states it, so the entry is not minted.
4. **Planner rule: a `Done when` line says what its test excepts.** The line for the chain standard says the page names no path that does not exist, and the test lists five names that stay as history (`test_live_sources_one_chain_standard.py:27`).
5. **Automated check: two Doctor live tests fail under load.** Of nine full live runs in 89.3's build, three were red on the ticket-store lock and two on the CPU budget test (89.3 result file line 374). 89.1 and 89.2 record one such failure each (result file lines 202 and 118). Doctor's ledger has no line with "ticket store". Proposed: a row for the lock timeout.

## Optional code follow-ups

- `DW-doctor-89-1-3` (high, open): the sweep reads DELETE for a closed-PR branch that names no station when the first station by name holding its Story key reads done and another holder does not.
- `DW-doctor-89-1-2` (medium, open): the `mcp-host` image copies `django_pyforge` without `pyforge.core`.
- The roster scan does not read every shape of a copy (89.1 result file lines 111 to 129), nor a literal that holds the station names and more (`DW-doctor-89-1`, low).

## Verdict

`accepted-with-open-items`.

- `Done when` 1, the three Stories done: holds.
- `Done when` 2, the roster scan reports no unheld copy: rests on 89.1's result file (line 65, `25 passed`) and its third review. Not rerun here.
- `Done when` 3, a v7 Story with no flag key is a finding and marshal refuses it: rests on 89.2's result file (lines 16 and 22) and its reviews. The named test is at `tests/scripts/test_flag_gate_check.py:3119`. Not rerun here.
- `Done when` 4, the chain standard names nothing that does not exist: not met to the letter. The page keeps `docs/specs/`, `docs/dreams/archive/`, `spec-archive/`, `docs/dreams/foo.md` and an archived copy of that file, none of which exists in this checkout, as history or as an example.

What a closure check has to weigh:

- Whether those five names satisfy line 4. No ruling on that was found. The test also lets several shapes of a false name pass (89.3 result file line 169).
- The two open rows of medium or higher severity above. `DW-doctor-89-3-5` (medium) reads `resolved`.
- Chain standard rows whose fix is a ruling: `DW-doctor-89-3-3`, `-6`, `-7` and `-9` (each low, open).
- 89.2 ran no whole suite of steward, core, herald, scribe or warden (89.2 result file line 150).
- The epic file carries no `status` key, though its three tickets read `done`.

## Assumptions

- The scope is the epic alone; the guild epics were read for their status and not judged.
- "Not met to the letter" on line 4 is this run's reading. The verdict is not `rejected` because the Story's `verify` line asks for a test of the names, and that test allows the five; a closure check or the operator may read it otherwise.
- No gate or test suite was run. The review reports are untracked files; findings are cited as the result files record them.
