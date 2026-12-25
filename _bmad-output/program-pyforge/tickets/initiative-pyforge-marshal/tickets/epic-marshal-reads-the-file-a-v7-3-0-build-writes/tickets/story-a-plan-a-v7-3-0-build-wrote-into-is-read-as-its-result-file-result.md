---
title: "a plan a v7.3.0 build wrote into is read as its result file is"
ticket: 6
status: done
---

# 142.6 result

## Verification & AC Proof

The paths are short. In `src/shared/packages/pyforge-marshal/src/pyforge/marshal/`, `supervisor` is `dispatch_supervisor/__main__.py`, `tree` is `core/dispatch.py`, `launch` is `cli/dispatch.py`, `drain` is `cli/drain_plan.py` and `reader` is `core/dispatch_harness_done.py`. `chain` is `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`. In `src/shared/packages/pyforge-marshal/tests/unit/`, V is `test_dispatch_reads_the_v7_3_0_result_file.py`, H is `test_dispatch_supervisor_blocked_halt.py`, A is `test_dispatch_judges_the_file_the_supervisor_reads_live_tree.py`, N is `test_land_gate_reads_markdown.py` and O is `test_dispatch_reads_a_blocked_reason_by_its_file_live_tree.py`. D is `src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_bullet_deferrals.py` and T is `tests/scripts/test_deferred_work_intake.py`. "Base" is the marshal and doctor source of `96175d05` and "base 2" the marshal source of `dab0ded5`, each first on the path, with the tests of this tree. `$S` is the scratch folder.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-267, a plan with `blocked`, a `blocked_reason` and no `## Auto Run Result`, in real git | supervisor `:937` | V `:151`, the 4 plan cases: edits kept or not, finalize switch on or off | base: 4 failed, `assert 'stopped_externally' == 'blocked'`; this source: passed |
| MARSHL-CAP-314, such a stop in a plan or a result file that holds an earlier build's `## Auto Run Result`, in real git (DW-marshal-142-6-1) | supervisor `:937` | V `:182`, 8 cases | base 2: 8 failed, `assert 'stopped_externally' == 'blocked'`; this source: passed |
| MARSHL-REQ-267, such a file whatever baseline it names, with that heading or without it | supervisor `:937` | V `:327` | base: 7 cases failed; base 2: 4 cases failed; this source: passed |
| MARSHL-REQ-267, a file with that heading and no `blocked_reason` is read by its baseline | supervisor `:939` | V `:385` | base and base 2: 1 case failed, the plan with `blocked_reason: null`, and the others passed; this source: passed |
| MARSHL-REQ-267, a blocked plan with neither gives no signal | supervisor `:939` | V `:405` | base: passed; this source: passed |
| MARSHL-REQ-267, a v6 story spec with a `blocked_reason` gives no signal | supervisor `:937` | H `:263` | base: passed; this source: passed |
| The journal's reason for a plan and for a result file, as a sentence without quotes, a `\|` block and a `>` block, finalize switch on or off (DW-marshal-142-6-2) | reader `:417` | V `:208`, 12 cases | base 2: 3 plan cases failed, `['harness pro...tracked spec'] == ['waits on a ruling']`; this source: passed |
| The same reason in the refusal of a relaunch, the drain's plan, the board and the stop before verification | reader `:417` | O `:54`, `:72`; N `:583`, `:627`, `:632`, `:658`, `:666` | base 2: the plan cases failed; this source: passed |
| No session starts on the file the worktree's own tree joins to the ticket while it reads `blocked`, whichever file the checkout names, a renamed Story too | tree `:250`, launch `:3567` | A `:113`, `:123`, `:131` | base 2: 10 cases failed, `assert [] == ['MRS-DISP-045']` or a launch recorded; this source: passed |
| The drain's plan announces that refusal | tree `:250`, drain `:364` | A `:141` | base 2: 3 cases failed; this source: passed |
| No session starts in a worktree whose ticket tree cannot be read, two files for one ticket among the reasons | tree `:258`, launch `:3569` | A `:262`, 10 cases | base 2: 10 cases failed, `assert [] == ['MRS-DISP-005']`; this source: passed |
| The drain's plan announces that refusal | tree `:258`, drain `:368` | A `:276`, 10 cases | base 2: 10 cases failed, `assert (0 == 1)`; this source: passed |
| MARSHL-REQ-269, a bullet of a plan with the key `review` or `blocked_reason` | chain `:3964`, `:4202` | D `:209`, 6 cases | base: 6 failed, `not enough values to unpack (expected 1, got 0)`; this source: passed |
| MARSHL-REQ-269, such a plan gives its `deferred:` list and its follow-ups, and no bullet of another section | chain `:4079`, `:4207` | D `:225` | base: failed, `['an old item'] == ['an old item...`; this source: passed |
| MARSHL-REQ-269, a plan with neither key at the top level gives no bullet | chain `:4202` | D `:242` | base: passed; this source: passed |
| MARSHL-REQ-269, the keys in a file that is no plan | chain `:4204` | D `:247` | base: passed; this source: passed |
| MARSHL-REQ-269, one ledger row after the first intake and none after a second | chain `:4207` | T `:428`, cases `review`, `blocked-reason`, `an-earlier-plan` | base: the first two failed, `[] == ['The reader ... on a blank.']`; this source: passed |
| MARSHL-CAP-314, a plan with neither key gives what it gave before | | `count.py`, `store_halt.py`, `store_deferrals.py`, output below | exit 0; `cmp` exit 0 twice |
| The rows DW-marshal-142-1-2, DW-marshal-142-2-2, DW-marshal-142-6-1 and DW-marshal-142-6-2, and the open row DW-marshal-142-6-3 | `deferred-work-ledger.md:12089`, `:12124`, `:12158`, `:12170`, `:12172` | `pixi run --frozen -e pyforge-guild deferred-work-check` | exit 0 |
| The `deferred-work` source on the live tree | | `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deferred-work` | exit 0 |
| Marshal's two suites and doctor's two | | the gates below | the gates below |

### The commits that hold the change

| Commit | What it holds | The row it closes |
| --- | --- | --- |
| `e1eec8cb` | The reader takes a follow-up from a plan a v7.3.0 build wrote into; the build settings and the texts that say so | DW-marshal-142-2-2 |
| `dab0ded5` | The supervisor gives the `blocked_reason` of a plan as it gives a result file's | DW-marshal-142-1-2 |
| `b7a1af35` | The supervisor takes that reason before any baseline; the launch and the drain's plan read the file the worktree's own ticket tree joins to the ticket, and refuse a worktree whose tree cannot be read | DW-marshal-142-6-1 |
| `17079aa7` | A plan's reason is read in each form of YAML text | DW-marshal-142-6-2 |
| `7e42af05` | An import the supervisor stopped using is taken out | |
| `43ad0cc2` | The usage text of the intake script names the plan | |
| `d9f71927` | The compiled skill and its citations | |

The lead's design commits, `c979b326`, `14b92aaa` and `2c866490`, stand before them; the text of the third is the lead's too. The change was first built and reviewed in other commits on the branch `w46c-marshal-6`, whose last one is `7547724f`.

### What else the launch reads from that file

The prompt, the check for a finished build and the follow-up flag read the file the worktree's own ticket tree joins to the ticket. Each case below has a `-plan.md` in the worktree and no file in the checkout.

| Read | Base 2 | This source | Test |
| --- | --- | --- | --- |
| The path in the prompt | the `-result.md` the checkout would have, which is not there | the plan | A `:297` |
| A plan that reads `built` | a second session starts (`$S/test_built_plan.py`: `launched=1 landed=0`) | the land step runs and no session starts | A `:308` |
| The same plan in the drain's plan | listed under `backlog` | listed under `land_only`, and the land gate dates the lines of the plan | A `:156` |
| A plan that reads `built` with `followup_review_recommended: true` | a session starts, and its launch record names no follow-up review | one session starts as a follow-up review, and the next dispatch lands | A `:319` |

### A worktree whose ticket tree cannot be read

The reviewed source, `7547724f`, searched for the blocked one of two files by a pattern. The search is out, and `ticket_file_in_worktree` raises where the tree cannot be read. `$S/probe4/test_states.py` printed what one dispatch does in each state of A `:262`, on three sources.

| The worktree holds | Base 2 | `7547724f` | This source |
| --- | --- | --- | --- |
| A plan and a result file, neither blocked | a session starts | a session starts | `MRS-DISP-005` |
| The same, the plan blocked | a session starts | `MRS-DISP-045` | `MRS-DISP-005` |
| The same, the plan blocked and naming the ticket by its Story file | a session starts | a session starts | `MRS-DISP-005` |
| The same, the result file blocked, the Story's file renamed in the checkout | a session starts | a session starts | `MRS-DISP-005` |
| The same, the plan blocked, the epic's folder renamed in the checkout | a session starts | a session starts | `MRS-DISP-005` |
| A file that is not UTF-8 beside the plan | a session starts | `UnicodeDecodeError` | `MRS-DISP-005` |
| A folder whose name ends `.md` | a session starts | `IsADirectoryError` | `MRS-DISP-005` |
| A dangling link whose name ends `.md` | a session starts | `FileNotFoundError` | `MRS-DISP-005` |
| A `tickets.toml` that does not parse | a session starts | a session starts | `MRS-DISP-005` |
| A file that is not UTF-8 under another epic of the station | a session starts | `UnicodeDecodeError` | `MRS-DISP-005` |

The reader takes the whole initiative, so a broken file under another epic refuses the launch too. The message for a file that is not UTF-8 carries the decoder's words, which do not name the file.

`$S/probe4/test_starve.py` ran four drain cycles over a ticket so refused. `reconcile_station_re_preflight` cleared its `MRS-DISP-005` block after each cycle, since the checkout holds the ticket, and the next cycle dispatched the ticket again and was refused again; no session started. A block of `MRS-DISP-045` stays.

### The red run

```text
$ PYTHONPATH=$S/base/src/shared/packages/pyforge-marshal/src .pixi/envs/pyforge-marshal/bin/python -m pytest V H -q -p no:cacheprovider
26 failed, 309 passed in 10.47s      exit 1
$ PYTHONPATH=$S/base4/src/shared/packages/pyforge-marshal/src .pixi/envs/pyforge-marshal/bin/python -m pytest A -q -p no:cacheprovider
37 failed, 8 passed in 82.41s        exit 1
$ PYTHONPATH=$S/base4/src/shared/packages/pyforge-marshal/src .pixi/envs/pyforge-marshal/bin/python -m pytest V N O H -q -p no:cacheprovider
35 failed, 607 passed in 28.69s      exit 1
$ PYTHONPATH=$S/base-search/src/shared/packages/pyforge-marshal/src .pixi/envs/pyforge-marshal/bin/python -m pytest A -q -p no:cacheprovider
20 failed, 25 passed in 29.86s       exit 1
$ PYTHONPATH=$S/base/src/shared/packages/pyforge-doctor/src .pixi/envs/pyforge-doctor/bin/python -m pytest D -q -p no:cacheprovider
7 failed, 117 passed in 1.82s        exit 1
$ PYTHONPATH=$S/base/src/shared/packages/pyforge-doctor/src .pixi/envs/pyforge-guild/bin/python -m pytest T -q -p no:cacheprovider
2 failed, 17 passed in 0.59s         exit 1
```

Of the 35, 6 are the cases of N `:606`, which ask for a function base 2 does not have. `base-search` is the marshal source of `7547724f`, and the 20 are the cases of A `:262` and `:276`.

### The green run

```text
$ .pixi/envs/pyforge-marshal/bin/python -m pytest A -q -p no:cacheprovider
45 passed in 26.06s                  exit 0
$ .pixi/envs/pyforge-marshal/bin/python -m pytest V N O H -q -p no:cacheprovider
642 passed in 12.53s                 exit 0
$ .pixi/envs/pyforge-doctor/bin/python -m pytest D -q
124 passed in 1.30s                  exit 0
$ .pixi/envs/pyforge-guild/bin/python -m pytest T -q
19 passed in 0.21s                   exit 0
```

### Tests of Story 142.5 that changed

Story 142.5 read a plan's `blocked_reason` as a scalar and a result file's as YAML text. The amended design reads both as YAML text, so these tests, which held the first half, ask for the reason of either file.

| Test at `96175d05` | Now |
| --- | --- |
| N `test_a_plan_s_blocked_reason_reads_as_before_story_142_1` | N `:583`: a plan and a result file by YAML, a v6 story spec by the scalar reader |
| N `test_a_result_file_is_known_by_its_name` | N `:606`: a plan's name counts too |
| N `test_the_supervisor_reads_a_halt_s_reason_by_the_file_s_name` | N `:627` |
| N `test_the_supervisor_s_stop_before_verification_does_too`, `test_the_board_does_too`, `test_a_drain_s_block_facts_do_too` | the names stay, and the plan cases expect the reason |
| O, both tests | O `:54` and `:72`: the plan cases expect the reason |

### The proof of the fixed rows

`pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk`: exit 1 at `d9f719278e` for one hunk of DW-marshal-142-2-2, `5 fixed row(s) in efb805bff2..d9f719278e`. No row has a preparatory commit to judge.

| Row | Exit code | Without the fix, with it, on `origin/main` | Hunks of its fix commit |
| --- | --- | --- | --- |
| DW-marshal-142-1-2 | 0 | fails, passes, absent | 1 pinned, 6 inert |
| DW-marshal-142-2-2 | 1 | fails, passes, absent | 2 pinned, 6 inert, 3 that are not Python, 1 unpinned |
| DW-marshal-142-6-1 | 0 | fails, passes, absent | 4 pinned, 3 inert, 1 pure addition they use |
| DW-marshal-142-6-2 | 0 | fails, passes, absent | 1 pinned, 1 pure addition it uses |
| DW-doctor-89-1-3, a row of doctor's Epic 89 | 0 | fails, passes, absent | 3 pinned, 1 inert, 1 that is not Python |

The unpinned hunk was `@@ -4064,15 +4068,15 @@` of `chain`, the line that takes the section `## Follow-ups` alone from a plan (`:4079`): the plan of T `:428` held one section. It holds two since the commit after this record, which also writes the row's `fixed` line. `pyforge steward preflight prove-row DW-marshal-142-2-2 --station pyforge-marshal --per-hunk` then exits 0: fails without the fix, passes with it, absent on `origin/main`.

### The count over the store

```text
$ .pixi/envs/pyforge-doctor/bin/python $S/count.py <worktree>        exit 0
plans 2356 keys {} raw-line keys []
unparseable []
auto run result by status {'total done': 2327, 'done': 1532, 'blocked': 2, 'total blocked': 26, 'total built': 1, 'total dropped': 1, 'total in-progress': 1}
follow-ups ['_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-deck-pull-commit-commits-and-three-cli-defects-c/tickets/story-herald-deck-pull-commit-commits-and-three-cli-de-plan.md']
$ python $S/store_halt.py <worktree>, on base and on this source     exit 0, exit 0
$ cmp $S/halt-base.txt $S/halt-final.txt                             exit 0
$ python $S/store_deferrals.py <worktree>, on base and on this source   exit 0, exit 0
$ cmp $S/def-base.txt $S/def-new.txt                                 exit 0
$ grep -c '^{' $S/def-new.txt
1284
```

`count.py` and `store_halt.py` take each tracked file under `_bmad-output/` whose name ends `-plan.md`. One of the 2,356, `epic-detect-plan.md` of marshal, is an epic's ticket, which the doctor's reader does not take as a Story's plan. `store_halt.py` reads each file as it stands and with its status set to `blocked`, with its own baseline and with another.

### The mutants

`python $S/mutants8.py` put one edit into a private copy of this source and ran A and `test_dispatch_runs_one_ticket.py`. `bash $S/mutants3.sh` did the same for the supervisor and the reader on V, N and H, on `7547724f`, whose files for them are the same. The doctor's half of `bash $S/mutants.sh` ran on D when the doctor's code was written; `git diff --stat` between that commit of `w46c-marshal-6` and this branch prints nothing for doctor's package.

```text
unmutated: exit 0, 72 passed
the-checkout-s-name-always: exit 1, 17 failed, 55 passed
any-ticket-s-file: exit 1, 2 failed, 70 passed
a-ticket-with-no-file-gives-none: exit 1, 20 failed, 52 passed
a-file-error-raises: exit 1, 4 failed, 68 passed
a-decoding-error-raises: exit 1, 4 failed, 68 passed
a-tree-error-falls-back: exit 1, 20 failed, 52 passed
the-launch-goes-on: exit 1, 10 failed, 62 passed
the-launch-is-silent: exit 1, 10 failed, 62 passed
the-drain-s-plan-is-silent: exit 1, 10 failed, 62 passed
the-drain-s-plan-raises: exit 1, 10 failed, 62 passed
baseline-first: exit 1, 12 failed, 626 passed
v6-spec-too: exit 1, 1 failed, 637 passed
plan-by-the-scalar-reader: exit 1, 14 failed, 624 passed
v6-spec-by-name: exit 1, 8 failed, 630 passed
unmutated-doctor: exit 0, 124 passed
no-review: exit 1, 5 failed, 119 passed
no-reason: exit 1, 2 failed, 122 passed
every-plan: exit 1, 4 failed, 120 passed
anywhere-in-line: exit 1, 1 failed, 123 passed
any-name: exit 1, 1 failed, 123 passed
whole-plan: exit 1, 1 failed, 123 passed
```

### The gates

The commands ran one at a time on this source, the ledger and the compiled skill as committed, at load averages from 3 to 12 on 16 processors. Doctor's two ran on `w46c-marshal-6`.

| Command | Exit code | Last line, or the finding |
| --- | --- | --- |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` | 0 | 14777 passed, 17 skipped; 27 passed, 4 skipped |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` | 1 | 1 failed, 824 passed: `test_spec_names_live_paths.py::test_every_allow_entry_is_still_carried`, `ALLOW entries whose capability no longer carries the token: [('MARSHL-CAP-49', '.claude/memory/MEMORY.md')]` |
| `git diff --quiet c438a83b --` that test, marshal's initiative ticket and its capabilities file | 0 | `3b7fc7bb`, a commit of the base, took the token out of the ticket |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` | 0 | 3649 passed |
| `pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`, the first run | 1 | 1698 passed; 1 failed, 3 passed: `test_check_speed_budget.py::test_doctor_check_completes_within_the_five_second_budget`, `spent a median 5.30s of CPU`, budget 5.0s |
| The same command, the second run | 0 | 1698 passed; 4 passed |
| `python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py -q -m ""`, alone, four times at load averages from 15.83 to 17.59 | 0, 1, 0, 1 | medians of the two that failed: 7.66s and 7.61s of CPU |
| The same, twice on base, at 13.58 and 19.76 | 0, 1 | median of the one that failed: 8.33s of CPU |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | 72 passed |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `python scripts/deferred_work_intake.py --fix --project marshal` | 0 | all 373 deferral(s) already in tracked ledger |
| `pixi run --frozen -e pyforge-guild python -m pyforge.doctor.sources deferred-work` | 0 | |
| `pixi run --frozen -e pyforge-guild deferred-work-check` | 0 | |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` | 0 | |
| `python scripts/bmad_override_check.py`, on `w46c-marshal-6`, whose `_bmad/` is the same files | 0 | |
| The same command here | 2 | `could-not-run -- _bmad/render/.gitignore is missing`: `bmad-setup` has not run in this worktree |
| `python -m pyforge.doctor.sources` with `story-status`, `chain-sprawl` and `home-path-citations` | 0, 0, 0 | |
| `python -m pyforge.doctor.sources docs-currency` | 2 | one finding: `docs/reference/roadmap.md: stale against its generator` |
| `python $S/check_cites7.py`, each citation of marshal's source in the compiled skill against the line it cited at `c438a83b` | 0 | 292 citations, 0 without the same text now; 167 map entries, 0 whose line lacks its name |

### Not run or not verified

- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`: not run.
- Doctor's two suites were not run again on this branch: they ran on `w46c-marshal-6`, whose doctor's package is the same files.
- The supervisor in a worktree whose tree raises a file error, which `ticket_plan_path` does not catch: read in the code (tree `:245`), not run.
- No v7.3.0 build was dispatched: the tests write the plans and the result files themselves.
- `docs/foundry/capability-id-map.yaml:8091` and `:4413` of marshal's PRD of 2026-07-25 say the rows DW-marshal-142-1-2 and DW-marshal-142-2-2 are open: not changed here, the lead's.
- `docs/reference/roadmap.md`: not regenerated.
- A plan whose YAML cannot be read, or whose frontmatter has no closing line: not a case of D, because the ticket store refuses the plan before its keys are read.
- The probes `$S/test_probe.py`, `$S/test_premise.py`, `$S/test_built_plan.py` and those under `$S/probe4/`: printed and read, with no assertion on the verdict.

## Follow-ups

- A session that writes a second file for its own ticket during its run, and stops `blocked` in it, gives no blocked signal. `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:245` gives no file for a ticket whose tree cannot be read, and the tree refuses to join a plan and a result file to one ticket (`src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:270`), so the supervisor reads neither. In a probe in real git, with a stop in either file and with or without edits, the run ended `stopped_externally` with the finalize switch off. With the switch on, as shipped, the supervisor committed and pushed the dispatch branch and, where each verification command exits 0, called the landing. The third review ran the real landing in that state: it refused with `MRS-DISP-072`, since no plan joins the ticket, so nothing merged and the run ended `stopped_externally`. With the stop in a plan alone each of the four runs ended `blocked`. v7.3.0 is told to write one file (`.agents/skills/bmad-agent-dev/references/factory-contract.md:24`). Severity: low
- A drain whose worktree's ticket tree cannot be read refuses the Story in every cycle and never ends by itself. The block-clearing rule keeps an `MRS-DISP-005` block only where the checkout lacks the ticket (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_re_preflight.py:149`), and this refusal is about the worktree, so each cycle clears the block and refuses again; `--max-cycles` is 0 by default. No session starts, and the drain goes on once the tree is repaired. Severity: low
- The refusal for a ticket file that is not UTF-8 names no file. The reader's error carries the bad bytes' position alone (`src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:144` for a ticket's file, `:168` for a `tickets.toml`), so an operator has to look for the file among the station's. Severity: low

## Review

2026-12-24, three independent reviews by one reviewer that built nothing: at `5909bbb4` (`FAIL (wording)`), at `7547724f` (`FAIL (wording)`) and at `d28d0d79` (`FAIL (code)`: the
proof of DW-marshal-142-2-2 left one hunk unpinned; the product code and the tests were found sound, and each clause of MARSHL-CAP-314 met). Since the third: the
commit that extends the intake's test also writes the row's `fixed` line, so the proof reads that test, and the row is proved (above); the row
DW-marshal-142-6-3 says what the real landing does; a neighbour's blocked file is judged in a test that fails without the ticket's reference; and the two minor code findings
are the rows DW-marshal-142-6-4 and DW-marshal-142-6-5.

The check of the epic for its closure, by another reader that built nothing, then read those changes at `3a0b9a7f`: it took each fix out on a private copy and saw both
tests fail, and found that the rows DW-marshal-142-6-4 and DW-marshal-142-6-5 carried the evidence of other lines, which is corrected.

Verdict: closed by the lead on 2026-12-24, after a third review that failed on the proof of one row and that check.
