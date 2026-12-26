---
title: "a guild cover may rest on a Story's result file"
ticket: 20
status: done
---

# 164.20 result

The entry covers `STEWRD-CAP-194`, `STEWRD-CAP-195` and `STEWRD-CAP-200`.

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py`. `S` is the builder's
scratch folder, `~/.cache/pyforge-w46/steward-164-20`. All runs are of 2026-12-24, on branch `w46b-steward`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| V1: a guild entry that names a station Story and cites that Story's done result file passes, by a case that fails on the test as it stood | `T:33`, `T:66`, `T:95`, `T:73` | `test_a_cover_may_rest_on_a_result_file` (`T:360`), case `result-file-cites-result-file` | red run: failed with `has no plan`. Green run: passed |
| V2: an entry that cites a result file which does not read done still fails | `T:142`-`T:143` | `test_a_cover_that_rests_on_the_wrong_result_file_is_a_problem` (`T:389`), case `result-file-not-done` (the file reads `in-review`) | green run: passed; the problem holds `cites a plan that is not done` |
| V3: an entry that names no station Story still fails | `T:119` | the same test, case `entry-names-no-story` | green run: passed; the problem holds `names no station Story` |
| V4: the entries the test passes today still pass | `T:95` reads `ledger_key` before the epic's number | `test_the_guild_covers_name_their_enforcing_work` (`T:210`), and `S/real_reading.py` | passed in the red run and in the green run. `live tree: guild entries covering a guild id=32 problems=[] covered ids=22` |
| V4: the present cases stand as they were | `T` from `def _plant(` to the line before `DOCTOR = ` | `diff <(git show 5e7752a4:T \| sed -n '/^def _plant($/,$p') <(sed -n '/^def _plant($/,/^DOCTOR = /p' T \| head -n -3)`, on the committed module | printed nothing, `diff exit=0`; the block at `5e7752a4` is 124 lines |
| V5: a cited result file that does not exist fails | `T:141` | case `result-file-missing` | green run: passed; the problem holds `cites a plan that does not exist` |
| V6: the result file of another Story than the one named fails | `T:154` | cases `another-story-of-the-epic` (named 89.1, cites 89.3) and `the-same-entry-of-another-epic` (named 90.1, cites 89.1) | green run: both passed; the problems hold `(89-3-)` and `(89-1-)` |
| V7: the reading of doctor Story 89.1's and 89.3's real result files | `T:85`-`T:96` | `.pixi/envs/pyforge-steward/bin/python S/real_reading.py <worktree> S`; also `test_the_result_file_of_a_real_v7_story_is_read` (`T:395`) | `names 89.1, cites the result file of 89.1: key='89-1-' status=done problems=[]`; `names 89.3, cites the result file of 89.3: key='89-3-' status=done problems=[]`; `names 89.1, cites the result file of 89.3: key='89-3-' status=done problems=[...]`, one problem, which ends `is the plan of another Story (89-3-), not doctor Story 89.1` |
| V8: a cited Story file whose name ends in `-result.md` is not read as a record | `T:40`, `T:133` | cases `a-story-file-beside-the-result-file` and `a-story-file-is-not-a-record` | green run: both passed |
| V9: a `ledger_key` decides where the entry has one | `T:95` | cases `a-ledger-key-gives-the-number` and `a-ledger-key-outranks-the-epic-number` | green run: both passed |

### Red run

The module under test was the one at `5e7752a4` with the new cases appended (`S/compose_red.py`), put at `T` by
`S/red_run.sh`, which runs `.pixi/envs/pyforge-steward/bin/python -m pytest T -q` and puts the final module back.

```
13 failed, 11 passed in 0.41s
exit=1
```

The 13 are the five cases of `test_a_cover_may_rest_on_a_result_file`, seven of the eight cases of
`test_a_cover_that_rests_on_the_wrong_result_file_is_a_problem`, and `test_the_result_file_of_a_real_v7_story_is_read`.
The eighth, `entry-names-no-story`, passed in the red run. Twelve failed on `has no plan`, and `plan-cites-result-file`
on `cites no plan of the station`.

### Green run

`.pixi/envs/pyforge-steward/bin/python -m pytest T -q`

```
24 passed in 0.29s
exit=0
```

### Each part reverted

`S/mutate.py` reverts one part of the change in a copy of `T` and runs the copy.

| Part reverted | Exit | Result |
| --- | --- | --- |
| cited paths end in `-plan.md` | 1 | 11 failed, 13 passed |
| the guild entry's own record is a `*-plan.md` | 1 | 12 failed, 12 passed |
| no number from the station's listing | 1 | 7 failed, 17 passed |
| a cited Story file counts as a record | 1 | 2 failed, 22 passed |
| the epic's number outranks `ledger_key` | 1 | 2 failed, 22 passed |
| the cited record's status is not compared with `done` | 1 | 2 failed, 22 passed |
| any listed epic gives the number | 1 | 2 failed, 22 passed |

### Gates

| Gate | Exit | Result |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-guild lint-types`, first run | 1 | `ruff-format pyforge-steward`: one added line of `T` to reformat; `ruff format` applied |
| `pixi run --frozen -e pyforge-guild lint-types`, final | 0 | |
| the pre-commit hooks, at the commit of `T` | 0 | |
| `.pixi/envs/pyforge-steward/bin/python -m pytest T -q`, final | 0 | 24 passed |
| `.pixi/envs/pyforge-steward/bin/python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`, final | 0 | 69 passed |
| `.pixi/envs/pyforge-doctor/bin/python -m pytest src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py -q` | 0 | 25 passed |

## Not run or not verified

- Steward's two whole suites.
- `detectors-ci`, `pr-preflight`, `spec_surface_check.py` and the `docs-currency` check.
  `scripts/.spec-surface-baseline.json` holds a hash for `T`.
  `git grep test_guild_covers_name_enforcing_work -- docs docs-site` exited 1, no match.
- A guild epic folder that holds both a plan and a result file for one entry.
- A `ticket:` or `status:` value written in quotes.
- A cited record that sits directly under an initiative's `tickets/`, outside an epic folder.

## Follow-ups

- The guild-cover test accepts a Story whose plan and result file disagree on `status`: it reads the file the cover cites (`src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py:73`). `_bmad/method/scripts/tickets.py` refuses such a tree, so no live case exists. From the review of 2026-12-24. Severity: low.
- The guild-cover test does not compare a minted key with the `ledger_key` of another entry of the epic, so two entries could share one key; none does today. `_minted_key` builds the key (`src/shared/packages/pyforge-steward/tests/meta/test_guild_covers_name_enforcing_work.py:85`). From the review of 2026-12-24. Severity: low.

## Review

2026-12-24, one independent review at `9132b155`: `FAIL (wording)`, code and tests found sound.

- Two docstring sentences of `T` were false. Corrected by the lead on the integration branch with the review's text;
  `T` then: 24 passed.
- Five minor findings on the code. Three go to the builder of Story 173.3, in a commit of its own: the message printed
  when no entry is the record's ticket, no case for `spike` and `bug`, and frontmatter that is never closed. Two stay:
  a plan and a result file for one ticket that disagree (`tickets.py` refuses that tree), and a minted key equal to
  another entry's `ledger_key` (none is today).
