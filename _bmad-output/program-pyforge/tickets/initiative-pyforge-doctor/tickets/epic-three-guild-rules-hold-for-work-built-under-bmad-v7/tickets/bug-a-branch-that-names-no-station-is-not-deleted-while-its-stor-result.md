---
title: "a branch that names no station is not deleted while its Story is open at another station"
ticket: 4
status: in-review
baseline_revision: "df7f2c25"
---

# 89.4 result

`T` is `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_worktree_sweep.py -q`.
`<scratch>` is the lane's scratch folder. The base script is `scripts/worktree_sweep.py` at `df7f2c25`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| V1: a key done at the first station and open at another reads DELETE before and INSPECT after, with stations and statuses named | `scripts/worktree_sweep.py:948`, `:955-956` | `T`, `test_a_branch_that_names_no_station_reads_done_only_when_every_holder_is_done` (`tests/scripts/test_worktree_sweep.py:264`) | base script: `assert ('DELETE', ...) == ('INSPECT', ...)`; this script: exit 0, 118 passed |
| V2: a key every holder has done reads DELETE | `scripts/worktree_sweep.py:953-954` | the same test, `tests/scripts/test_worktree_sweep.py:276`; `shared_keys.py` below | exit 0; `(True, 'DELETE'): 433` |
| V3: a dropped holder reads INSPECT | `scripts/worktree_sweep.py:952` | the same test, the `("done", "dropped")` pairs at `tests/scripts/test_worktree_sweep.py:271`; `shared_keys.py` | exit 0; `87-2-planted ... done at marshal, dropped at steward`, `new INSPECT` |
| V4: a branch that names its station reads as before | `scripts/worktree_sweep.py:945-947` | `T`, the `named-station-*` cases of `test_a_named_station_and_a_single_or_absent_holder_read_as_before` (`tests/scripts/test_worktree_sweep.py:315`); `shared_keys.py` | exit 0; `branch names that carry a station: 9272 verdicts that differ from the base script: 0` |
| V5: a key one station holds, and a key no station holds, read as before | `scripts/worktree_sweep.py:949-950`, `:953-954` | `T`, the `one-holder-*`, `no-station-has-a-tree` and `no-holder-of-the-key` cases of the same test; `shared_keys.py` | exit 0; `keys one station holds: 701 verdicts that differ from the base script: 0` |
| V6: on the live tree, no key with a holder that is not done gives DELETE. 25 shared keys have such a holder, and in 17 of them the first holder by name is done. Of the row's seventeen, 40-1 and 49-1 now read DELETE, because every holder of each reads done | `scripts/worktree_sweep.py:948-956` | `.pixi/envs/pyforge-guild/bin/python <scratch>/shared_keys.py "$PWD"` | exit 0; `this script reads DELETE with a holder not done: 0` |
| V7: the row DW-doctor-89-1-3 is resolved with a path:line | `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md:5210` | `deferred-work`, `hunk-survival-check`, `prove-row` (Checks) | each exit 0 |
| V8: a station whose tree cannot be read does not let such a branch read done (not in the `verify` line) | `scripts/worktree_sweep.py:316`, `:951`, `:953` | `T`, `test_a_station_whose_tree_cannot_be_read_may_hold_any_key` (`tests/scripts/test_worktree_sweep.py:334`); `<scratch>/unreadable.py` | exit 0; `steward's tree fails: INSPECT -- pull request closed but story is done at scribe, unreadable at steward` |

### The live tree

`shared_keys.py` gives `verdict_for_remote_branch` a branch `<key>-planted` with a closed pull request and the
ancestor test stubbed to false, under this script and the base script. Its output, without the per-key lines:

```
stations read: atlas, doctor, herald, marshal, mason, scribe, steward, warden
keys: 1159 {'shared': 458, 'all_done': 433, 'a_holder_not_done': 25}
new verdicts (every holder done, verdict) -> count: {(True, 'DELETE'): 433, (False, 'INSPECT'): 25}
first holder done and a later one not: 17 22-3 22-4 29-2 33-2 39-2 44-1 44-10 44-11 44-2 44-4 44-5 44-6 44-8 44-9 76-1 76-2 87-2
base script reads DELETE with a holder not done: 17 22-3 22-4 29-2 33-2 39-2 44-1 44-10 44-11 44-2 44-4 44-5 44-6 44-8 44-9 76-1 76-2 87-2
this script reads DELETE with a holder not done: 0
keys one station holds: 701 verdicts that differ from the base script: 0
branch names that carry a station: 9272 verdicts that differ from the base script: 0
```

### Callers and readers

`git grep -n 'ledger_status_for_branch' -- '*.py'`:

```
scripts/worktree_sweep.py:122:#: order, so ``ledger_status_for_branch`` names the holders of a shared key in it.
scripts/worktree_sweep.py:932:def ledger_status_for_branch(branch: str, ledgers: dict[str, dict[str, str]]) -> str:
scripts/worktree_sweep.py:1088:        status = ledger_status_for_branch(branch, ledgers)
```

| Reader | What it gets |
|--------|--------------|
| `verdict_for_remote_branch`, `scripts/worktree_sweep.py:1089`, `status in DONE_STATUSES` (`['done']`) | a holder's status, or the text that names the holders, which is not in the set |
| `verdict_for_remote_branch`, `scripts/worktree_sweep.py:1091`, the reason string | the same value, for example `done at scribe, blocked at steward` |
| `classify_remote_branches`, `scripts/worktree_sweep.py:1107`, `RemoteBranchRow.reason` | that reason string |

### Red runs

Test first, before the lookup changed: `T`, exit 1.

```
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_that_names_no_station_reads_done_only_when_every_holder_is_done
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_that_names_no_station_reads_every_holder_not_the_first_two
2 failed, 111 passed in 11.06s
```

Test first, with the lookup changed and before `Ledgers` was added: `T`, exit 1.

```
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_tree_cannot_be_read_may_hold_any_key[one-done-holder]
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_tree_cannot_be_read_may_hold_any_key[two-done-holders]
2 failed, 116 passed in 19.47s
```

The final test file against the base script (`git show df7f2c25:scripts/worktree_sweep.py` written over the script,
then restored): `T`, exit 1.

```
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_that_names_no_station_reads_done_only_when_every_holder_is_done
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_that_names_no_station_reads_every_holder_not_the_first_two
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_tree_cannot_be_read_may_hold_any_key[one-done-holder]
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_tree_cannot_be_read_may_hold_any_key[two-done-holders]
4 failed, 114 passed in 15.20s
```

Green: `T`, exit 0, `118 passed`.

## Checks

Red:

| Command | Exit | Output |
|---------|------|--------|
| `pixi run --frozen -e pyforge-guild detectors-ci` | 1 | `tea_playwright_check` (doctor 89.4, marshal 142.6, guild 1.2 3.14 4.15) and `docs-currency` (`docs-currency-generated-stale`, `docs/reference/roadmap.md`) |
| `python scripts/tea_playwright_check.py`, after doctor's matrix was regenerated | 1 | `OK pyforge-doctor: 263 story ids covered`; `DRIFT pyforge-marshal: ... 142.6`; `DRIFT guild: ... 1.2, 3.14, 4.15` |
| `ruff check scripts/worktree_sweep.py tests/scripts/test_worktree_sweep.py`, by hand | 1 | 13 and 15 findings; the same 13 and 15 on the two files at `df7f2c25`, line numbers ignored |

Green:

| Command | Exit | Output |
|---------|------|--------|
| `T` | 0 | 118 passed |
| `pixi run --frozen -e pyforge-guild scripts-lib-test` | 0 | 1835 passed, 3 skipped |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deferred-work` | 0 | `deferred-work: ok` |
| `pixi run --frozen -e pyforge-guild hunk-survival-check` | 0 | `every fix of the 1 row(s) resolved ... still stands` |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 | 3637 passed |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` | 0 | 1698 passed; 4 passed |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | 72 passed |
| `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-doctor-89-1-3 --station doctor` | 0 | `without-fix: fails`, `with-fix: passes`, `origin-main: absent` |
| the same with `--per-hunk` | 0 | `not-judged` the how-to page (not Python); `inert` `scripts/worktree_sweep.py @@ -118,8 +118,8 @@` |

`docs-currency` named one stale page in the `detectors-ci` run: `docs/reference/roadmap.md`, which its generator
writes. It was not regenerated.

## Not run or not verified

- `scripts/worktree_sweep.py` was not run with `--execute`, and `--remote` was not run, so the branches on GitHub
  were not listed.
- `pr-preflight`, `spec_surface_check.py` and the roadmap generator were not run.
- `pyforge-doctor-scripts-test`, `pyforge-doctor-aggregate-scripts-test` and the coverage gates were not run.

## Review

2026-12-24, one independent review at `6d0b53fa`: `FAIL (wording)`, code and tests found sound (118 passed on the head; 4 failed, 114 passed on
the script of `df7f2c25`; ten mutants each red; over the live tree no DELETE with a holder not done). The lead corrected three sentences
with the reviewer's text: row V6 of this file, the passage in `docs/how-to/manage-worktrees-with-bmad.md` and the docstring of
`ledger_status_for_branch`. The review also found that the script keeps the last pull request read for a branch name and that a station with no
ticket list is not counted as unreadable; both were so before this bug, and bug 89.6 is minted for them.

Verdict: closed by the lead on 2026-12-24 under the operator's rule for a review that fails on wording alone (the steward Dream's entry "How
the rest of the v7.3.0 effort is built"). The reviewer did not read the corrected sentences.
