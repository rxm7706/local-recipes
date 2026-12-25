---
title: "the branch sweep reads every pull request of a branch, and a missing ticket list as unreadable"
ticket: 6
status: in-review
baseline_revision: "7e5c93b2"
---

# 89.6 result

`T` is `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_worktree_sweep.py -q`.
`<scratch>` is the lane's scratch folder. The base script is `scripts/worktree_sweep.py` at `7e5c93b2`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| V1: a branch with an open pull request reads KEEP whatever the order and the state of its others | `scripts/worktree_sweep.py:1038-1041`, `:1125-1126` | `T`, `test_a_branch_with_an_open_pull_request_reads_keep` (`tests/scripts/test_worktree_sweep.py:374`) | base script: 3 cases fail, `('DELETE', ...)` or `('INSPECT', ...) == ('KEEP', ...)`; this script: exit 0, 141 passed |
| V2: with none open the newest one decides, in either order | `scripts/worktree_sweep.py:1037-1041` | `T`, `test_with_no_open_pull_request_the_newest_one_decides` (`tests/scripts/test_worktree_sweep.py:392`) | base script: 2 cases fail; this script: exit 0 |
| V3: a station with no initiative folder or no ticket list makes a closed branch that names no station read INSPECT and is named | `scripts/worktree_sweep.py:312-319`, `:955-958` | `T`, `test_a_station_whose_initiative_or_ticket_list_is_missing_counts_as_unreadable` (`tests/scripts/test_worktree_sweep.py:533`) and the `no-readable-holder` case of `test_a_station_whose_tree_cannot_be_read_may_hold_any_key` | base script: 3 cases fail; this script: exit 0 |
| V4: a branch with one pull request reads as before | `scripts/worktree_sweep.py:1037-1041` | `T`, `test_a_branch_with_one_pull_request_reads_as_before` (`tests/scripts/test_worktree_sweep.py:403`), which passes on the base script and on this one; `<scratch>/live_verdicts.py` | exit 0; `made single-pull-request cases compared: 62694 \| differing: 0` |
| V5: over the live tree no verdict changes for a branch with one pull request | `scripts/worktree_sweep.py:1035-1041` | `.pixi/envs/pyforge-guild/bin/python <scratch>/live_verdicts.py "$PWD"` | exit 0; output below |
| V6 (lane point 1): a branch whose pull request falls outside the list does not read DELETE for that reason | `scripts/worktree_sweep.py:963`, `:1020-1023`, `:1058-1059`, `:1127-1128` | `T`, `test_a_list_that_reaches_its_limit_deletes_no_branch` (`tests/scripts/test_worktree_sweep.py:410`) and `test_a_list_below_its_limit_is_read_as_whole` (`tests/scripts/test_worktree_sweep.py:422`) | base script: the 2 cut-list cases fail, `('DELETE', ...) == ('INSPECT', ...)`; this script: exit 0 |
| V7 (lane point 2): a merged pull request with commits pushed afterwards | `scripts/worktree_sweep.py:1418` (not changed) | `.pixi/envs/pyforge-guild/bin/python <scratch>/pushed_after_merge.py "$PWD" <rev>` | exit 0 at both revisions; output below; row `DW-doctor-89-6-1` |
| V8 (lane point 3): the how-to says what the sweep does with a missing folder or list and which pull request decides | `docs/how-to/manage-worktrees-with-bmad.md:50` | `grep -c 'is not counted. A merged PR' docs/how-to/manage-worktrees-with-bmad.md` | exit 1, prints `0` |
| V9: a merged or closed pull request from a fork does not decide a branch here (not in the `verify` line) | `scripts/worktree_sweep.py:1005`, `:1035-1036` | `T`, `test_a_merged_or_closed_pull_request_from_a_fork_does_not_decide_a_branch_here` (`tests/scripts/test_worktree_sweep.py:493`) | base script: `('DELETE', 'pull request merged') == ('INSPECT', ...)`; this script: exit 0 |
| V10 (the lead's addition): a list that could not be read gives no DELETE, and the reason says to check `gh` | `scripts/worktree_sweep.py:978-979`, `:1014-1019`, `:1058-1059`, `:1127-1128` | `T`, `test_a_list_whose_read_raises_deletes_no_branch` (`tests/scripts/test_worktree_sweep.py:458`), `test_an_answer_that_is_not_a_list_deletes_no_branch` (`tests/scripts/test_worktree_sweep.py:466`), `test_a_gh_that_exits_non_zero_deletes_no_branch` (`tests/scripts/test_worktree_sweep.py:476`) | script at `354f54d7`: 7 cases fail, `('DELETE', 'tip is an ancestor of origin/main') == ('INSPECT', ...)`; this script: exit 0 |
| V11 (the lead's addition): a caller that passes its own `states` or `pr_reader` reads as before | `scripts/worktree_sweep.py:1052-1060`, `:1127-1128` | `T`, `test_a_caller_s_own_facts_read_as_before` (`tests/scripts/test_worktree_sweep.py:481`), which passes on the script at `354f54d7` and on this one | exit 0 |

### Which field says which pull request is newest

`.pixi/envs/pyforge-guild/bin/python <scratch>/pr_order.py`, exit 0, over `<scratch>/live-prs.json`, which is
`gh pr list --repo rxm7706/local-recipes --state all --limit 2000 --json headRefName,state,number,createdAt,updatedAt,isCrossRepository`
(exit 0, gh 2.86.0):

```
order by createdAt equals order by number: True
order by updatedAt equals order by number: False
pull requests: 27 | numbers: 1 to 27 | head names: 26
heads with more than one: {'claude/project-thread-q6jl2o': [(6, 'MERGED'), (7, 'MERGED')]}
from a fork: 0
```

### The live tree

`<scratch>/live_verdicts.py` loads this script and the base script, gives each script's own reader the saved list
through a stand-in for `gh`, and compares `verdict_for_remote_branch` over the `origin` heads and over made names.

```
pull requests in the list: 27 | head names: 26
stations unreadable on this tree: []
station maps equal to the base script's: True
origin branches, by how many listed pull requests each has: {1: 2, 0: 1}
origin branches whose verdict differs from the base script: 0
story keys: 1161 | made names: 10449
made single-pull-request cases compared: 62694 | differing: 0
```

The ticket lists on this tree (`[ -f <initiative>/tickets/tickets.toml ]`, and the same file in each `epic-*` folder):
each of the nine initiatives has its list; `initiative-pyforge-steward` has 5 epic folders without one and the other
eight have 0.

### A commit pushed after the merge

`<scratch>/pushed_after_merge.py` builds a bare `origin` and two clones under the scratch folder, squash-merges a
branch, and calls `classify_remote_branches` with a `merged` pull request and then `execute_remote_deletes` with
`apply=True` against that bare repository. A: the new commit is pushed before the read. B: after the read and before
the delete. The output at `7e5c93b2` and at `b96c7425` has these lines, both exit 0:

```
A, pushed before the read: DELETE -- pull request merged
  after the delete: verdict DELETE, findings 0, branch on origin False
  the later commit is held on origin by: refs/tags/archive/heads/feature-a
B, pushed after the read: DELETE -- pull request merged
  after the delete: verdict DELETE, findings 0, branch on origin False
  the later commit is held on origin by: (no ref on origin)
```

### Callers and readers

`git grep -n 'load_ledgers\|ledger_status_for_branch(\|load_pr_states_from_github\|github_pr_reader' -- 'scripts/*.py' 'src/**/*.py'`
lists `scripts/worktree_sweep.py` alone. In it:

| Reader | What it gets |
|--------|--------------|
| `gather`, `scripts/worktree_sweep.py:491`, the local worktree sweep | `load_ledgers()`'s map for the worktree's own station; `not-in-ledger` where the station has none |
| `verdict_for_remote_branch`, `scripts/worktree_sweep.py:1134-1135`, `status in DONE_STATUSES` | a holder's status, `not-in-ledger`, or the text that names holders and unreadable stations |
| `verdict_for_remote_branch`, `scripts/worktree_sweep.py:1124-1133`, the pull request state | `open`, `merged`, `closed`; `unknown` with `incomplete`, the reason, for a branch with no open pull request in a list that may be incomplete; or `None` |

### Red runs

The tests before the script changed (`T`, exit 1):

```
10 failed, 122 passed in 64.20s (0:01:04)
```

The fork test before its fix (`T`, exit 1):

```
FAILED tests/scripts/test_worktree_sweep.py::test_a_merged_or_closed_pull_request_from_a_fork_does_not_decide_a_branch_here
1 failed, 132 passed in 11.10s
```

The tests for an unread list before the script changed, on the script of `354f54d7` (`T`, exit 1):

```
7 failed, 134 passed in 10.93s
```

Each of the 7 failures reads `('DELETE', 't... origin/main') == ('INSPECT', '...it: check gh')`.

The final test file against the base script (`git show 7e5c93b2:scripts/worktree_sweep.py` written over the script, then restored):
`T`, exit 1.

```
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_tree_cannot_be_read_may_hold_any_key[no-readable-holder]
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_with_an_open_pull_request_reads_keep[others0]
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_with_an_open_pull_request_reads_keep[others1]
FAILED tests/scripts/test_worktree_sweep.py::test_a_branch_with_an_open_pull_request_reads_keep[others2]
FAILED tests/scripts/test_worktree_sweep.py::test_with_no_open_pull_request_the_newest_one_decides[MERGED-CLOSED-expected0]
FAILED tests/scripts/test_worktree_sweep.py::test_with_no_open_pull_request_the_newest_one_decides[CLOSED-MERGED-expected1]
FAILED tests/scripts/test_worktree_sweep.py::test_a_list_that_reaches_its_limit_deletes_no_branch[False]
FAILED tests/scripts/test_worktree_sweep.py::test_a_list_that_reaches_its_limit_deletes_no_branch[True]
FAILED tests/scripts/test_worktree_sweep.py::test_a_list_whose_read_raises_deletes_no_branch[no-gh]
FAILED tests/scripts/test_worktree_sweep.py::test_a_list_whose_read_raises_deletes_no_branch[not-json]
FAILED tests/scripts/test_worktree_sweep.py::test_a_list_whose_read_raises_deletes_no_branch[no-output]
FAILED tests/scripts/test_worktree_sweep.py::test_an_answer_that_is_not_a_list_deletes_no_branch
FAILED tests/scripts/test_worktree_sweep.py::test_a_gh_that_exits_non_zero_deletes_no_branch[no-output]
FAILED tests/scripts/test_worktree_sweep.py::test_a_gh_that_exits_non_zero_deletes_no_branch[part-of-a-list]
FAILED tests/scripts/test_worktree_sweep.py::test_a_gh_that_exits_non_zero_deletes_no_branch[an-empty-list]
FAILED tests/scripts/test_worktree_sweep.py::test_a_merged_or_closed_pull_request_from_a_fork_does_not_decide_a_branch_here
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_initiative_or_ticket_list_is_missing_counts_as_unreadable[the initiative folder]
FAILED tests/scripts/test_worktree_sweep.py::test_a_station_whose_initiative_or_ticket_list_is_missing_counts_as_unreadable[the ticket list]
18 failed, 123 passed in 12.85s
```

Green on this script (`T`, exit 0): `141 passed in 11.76s`.

### Checks

Red first. Exit codes are read from the command, not through a pipe. Each env is pixi's, with `--frozen`, and
`TMPDIR` under `<scratch>`.

| Gate | Exit | Output |
|------|------|--------|
| `detectors-ci` (`-e pyforge-guild`), at `501e6f1d` with this file and the matrix uncommitted | 1 | `tea_playwright_check`: matrix lacks marshal 142.6 and guild 1.2, 3.14, 4.15 (doctor: `265 story ids covered`). `docs-currency`: `docs/reference/roadmap.md` stale against `scripts/docs_roadmap.py`, left for the lead. `spec-surface`, `deferred-work`, `hunk-survival` pass |
| `pyforge-doctor-live-test` (`-e pyforge-doctor`), first run | 1 | `1 failed, 1697 passed`: `test_the_source_reads_a_report_for_each_initiative_of_this_repository`, `timed out waiting for ticket store`; `uptime` showed load averages above 10 afterwards |
| that test's file alone | 0 | `1 passed` |
| `pyforge-doctor-live-test`, second run | 0 | `1698 passed`, then `4 passed` |
| `pyforge-doctor-test` (`-e pyforge-doctor`) | 0 | `3637 passed` |
| `T` | 0 | `141 passed`, at `15bbcf73` |
| `lint-types` (`-e pyforge-guild`) | 0 | at `15bbcf73` |
| `python -m pyforge.doctor.sources deferred-work` | 0 | `deferred-work: ok`, at `15bbcf73` with the row's new line numbers |
| `hunk-survival-check` | 0 | `hunk-survival: ok` |
| `scripts-lib-test` | 0 | `1850 passed, 3 skipped` |
| `pytest .../tests/meta/test_station_tests_trigger_map.py` (`-e pyforge-steward`) | 0 | `72 passed` |
| `pyforge steward preflight prove-row DW-doctor-89-1-3 --station doctor --per-hunk` | 0 | `is proved` |

`T`, `lint-types`, `deferred-work` and `ruff` were run again after `15bbcf73`; the other rows are from the tree at
`b96c7425` or `501e6f1d` and were not run again.

`ruff check` by hand on the two changed Python files exits 1 at `7e5c93b2` and here, with the same 13 and 15 findings
(the sorted messages, without line numbers, compare equal).

The `docs-currency` page this change makes stale is `docs/reference/roadmap.md`.

### Not run or not verified

- `scripts/worktree_sweep.py` was not run as a command, with or without `--execute` or `--retire`.
- The list the sweep asks for was not exercised past 27 pull requests, so `gh`'s paging up to 5000 was not run.
- The unread-list tests use a shell script named `gh`. The real `gh`'s answer to a network or a sign-in failure was not
  run, and a `gh` that times out was not run (`TimeoutExpired` is a `SubprocessError`, caught at `scripts/worktree_sweep.py:1014`).
- A JSON list with an entry that is not a table, or lacks `headRefName` or `state`, is still read with that entry skipped
  and is not marked incomplete (read at `scripts/worktree_sweep.py:1026-1031`, not run).
- The probe ran the delete for a `merged` pull request only; the other `DELETE` reasons share the delete code (read, not run).
- `--force-with-lease` as a fix for `DW-doctor-89-6-1` was not tried.
- A station with an initiative folder and no `tickets/tickets.toml` now gives its local worktrees `not-in-ledger` (read at
  `scripts/worktree_sweep.py:491`, not run); the live tree has no such station.
- A missing epic folder, or a missing `tickets/` folder or `tickets.toml` inside one, is not counted as a missing list, so a DELETE can follow
  (row DW-doctor-89-6-2).
- The fork case ran on made payloads; the live list has no pull request from a fork.
- `spec_surface_check.py`, the roadmap regeneration and the full `pr-preflight` were not run, as the lane brief says.

## Review

2026-12-24, one independent review at `9f34b9fa`: `FAIL (wording)`, code found sound and each part of the `verify` line met (141 passed on the
head; 18 failed, 123 passed on the script of `7e5c93b2`; 62,694 made cases and 27 branches with one pull request read as before). The lead
then corrected the docstring of `load_pr_states_from_github` and the memlog's line on forks with the reviewer's text, put a closed pull request
of a fork into the fork test, which held a merged one alone, and wrote the rows DW-doctor-89-6-2 and DW-doctor-89-6-3 from the report. The
message of commit `15bbcf73` says the reason tells whether to raise the limit; it says that the limit was reached.

Verdict: closed by the lead on 2026-12-24 under the operator's rule for a review that fails on wording alone (the steward Dream's entry "How
the rest of the v7.3.0 effort is built"). The reviewer did not read these last changes.
