---
title: "the land gate reads a result file's sections through a markdown parser"
ticket: 5
status: done
---

# 142.5 result

The paths are short. `gate` is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py`. In `src/shared/packages/pyforge-marshal/tests/unit/`, N is `test_land_gate_reads_markdown.py`, L is `test_dispatch_reads_a_blocked_reason_by_its_file_live_tree.py` and R is `test_dispatch_reads_the_v7_3_0_result_file.py`. "Base" is marshal's source at `bb512b8f` with this Story's tests. "The fix round" is what followed the review of `dfe32077`. The scratch folder is `/home/rxm7706/.cache/pyforge-w46/marshal-142-5`.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-314, form 1, an inner fence indented eight | gate `:580` | N `:72`, 8 cases | base: 8 failed, `permitted=True`; this source: passed |
| MARSHL-CAP-314, form 2, a fence line indented four | gate `:580` | N `:79`, 10 cases | base: 10 failed, `assert not True`; this source: passed |
| MARSHL-CAP-314, form 3, a level-1 and an underlined heading after a failing verdict | gate `:580` | N `:87`, 6 cases | base: 6 failed, `assert not True`; this source: passed |
| MARSHL-CAP-314, form 4, a review heading in an HTML comment | gate `:580` | N `:101`, 2 cases | base: 2 failed, `permitted=True`; this source: passed |
| MARSHL-CAP-314, form 5, the markers `+ ` and `1. ` | gate `:555` | N `:110`, 7 cases | base: 5 failed, `assert False`, the cases `-` and `*` passed; this source: passed |
| MARSHL-CAP-314, form 6, the heading `## The review_model key` | gate `:463` | N `:121`, 5 cases | base: 4 failed, `assert False`, the case `## The preview` passed; this source: passed |
| MARSHL-REQ-267, a plan's `blocked_reason`: an indented key, a sentence without quotes, `null` | gate `:395`, `cli/dispatch.py:2757`, `:3763`, `:3772`, `cli/drain_plan.py:424`, `cli/status.py:1728`, `dispatch_supervisor/__main__.py:835`, `:943` | N `:583`, 8 cases; N `:624`, `:631`, `:657`, `:668`; L `:53`, `:73` | base: 8 failed, `'the fallback' == 'nested'`, `'waits on a ruling' == 'the fallback'`, `'the fallback' == 'null'` among them; the `plan` case of each caller failed; this source: passed |
| the two shapes of the round that was not landed | gate `:580` | N `:157`, 4 cases, on the source of `776d491d` by `red-unlanded.sh` | `776d491d`: exit 1, 4 failed, `permitted=True`; base: 4 failed, refused with `failed_heading`; this source: passed |
| a file at the parser's nesting limit is refused | gate `:599` | N `:479`, 16 cases: lists 9, 10, 11 and 40 deep, quotes 18, 19, 20 and 40 deep, with `review: medium` and with `none` | the mutants without the refusal and with the limit one higher: 12 failed each; this source: passed |
| every tracked result file and plan gives the gate's verdict it gave before | gate `:688` | `store_count.py`, output below; `store_fix.py` in "The fix round" | exit 0, no difference in a result file or a plan; `store_fix.py`: exit 0, no difference as the files stand |
| `markdown-it-py` in the two manifests and in the lock | `src/shared/packages/pyforge-marshal/pixi.toml:45`, `src/shared/packages/pyforge-marshal/pyproject.toml:51`, `pixi.lock:77872`, `:77920`, `:77967`, `tests/packaging/test_dependency_completeness.py:90` | `.pixi/envs/pyforge-guild/bin/pixi lock`, pixi 0.85.0; `pixi install --frozen -e pyforge-marshal` | exit 0 and exit 0; of the 3233 package records 3 differ, marshal's own, each with the added line `markdown-it-py >=4.2,<5` |
| the row DW-marshal-142-1-3 | `deferred-work-ledger.md:12098` | `python scripts/deferred_work_check.py` | exit 0 |
| marshal's two suites exit 0 | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | NOT VERIFIED: not run, owed on the lead's go |

`pixi lock` also changed the label `source=hash-mapping` or `source=compressed-mapping` in five purl lines of jiter (two records), platformdirs, pydantic-core and pynacl. Those five lines are put back as they were, by a script (`pixi.lock.solved` in the scratch folder is the file `pixi lock` wrote).

The count over the store, `store_count.py`, exit 0. "Other" is a file with a `status` that is no plan and no result file. Its lines from "of them permitted" on are shortened to the plans and result files as they stand:

```text
files with a status: {'other outside the store': 494, 'plan outside the store': 5, 'other': 877, 'plan': 2358, 'result': 27}
files with a review section: {'other': 34, 'plan': 169, 'result': 22, 'other outside the store': 8}
gate judgements:
   other as it stands 1754
   other with review: medium 1754
   other outside the store as it stands 988
   other outside the store with review: medium 988
   plan as it stands 4715
   plan with review: medium 4715
   plan outside the store as it stands 10
   plan outside the store with review: medium 10
   result as it stands 54
   result with no review key 16
   result with review: medium 38
of them permitted (kind, form, own status, permitted):
   plan as it stands False False 45
   plan as it stands False True 2312
   plan as it stands True False 74
   plan as it stands True True 2284
   result as it stands False True 27
   result as it stands True False 5
   result as it stands True True 22
gate judgements that differ: 33
blocked reasons read (kind, states one): {('plan outside the store', False): 5, ('plan', False): 2289, ('result', False): 24, ('plan', True): 69, ('result', True): 3}
blocked reasons that differ: 0
```

The 33 judgements that differ, by `store_sum.py`: 19 files, none a plan or a result file, and a `review` key put into each by the script; refused before and after, with another reason.

```text
33
other | with review: medium | permitted False to False | level-1 title holds the word | 28
other | with review: medium | permitted False to False | deferred-work-ledger.md | 1
other | with review: medium | permitted False to False | preserved-work-refs-2026-10-04-review.md | 2
other outside the store | with review: medium | permitted False to False | level-1 title holds the word | 2
19 files
```

Red runs, each by `red.sh` in the scratch folder, which runs `python -m pytest -q` with the base's source before this tree's:

| Log | Tests | Exit | Last line |
| --- | --- | --- | --- |
| `red-4-new.txt` | N | 1 | 244 failed, 55 passed |
| `red-3-live.txt` | L | 1 | 2 failed, 2 passed |
| `red-4-r.txt` | R | 1 | 28 failed, 241 passed |
| `red-unlanded.txt`, on the source of `776d491d` | N `-k never_closes_lands_no_file` | 1 | 5 failed, 156 deselected |

In N, 5 of the 244 (`:603`) fail for want of `is_result_file`, and the case `[quoted]` of `:583` for want of the argument `path`.

Green runs, each `~/.cache/pyforge-w46/when-quiet-ends.sh .pixi/envs/pyforge-marshal/bin/python -m pytest <files> -q -p no:cacheprovider`, on the source of `cd505b0c`, before the fix round:

| Files | Exit | Last line |
| --- | --- | --- |
| N | 0 | 161 passed |
| L | 0 | 4 passed |
| R | 0 | 269 passed |
| `tests/unit/`: `test_dispatch_land_only_spec_gate_89_1.py`, `test_land_gate_reads_earlier_plans_live_tree.py`, `test_build_session_rules_render.py`, `test_dispatch_harness_done.py`, `test_ticket_dispatch_readers.py`, `test_dispatch_supervisor_blocked_halt.py`, `test_dispatch_supervisor_spec_block.py`, `test_ticket_status.py`, `test_status.py` | 0 | 536 passed |
| `tests/unit/`: `test_dispatch_supervisor_main_loop.py`, `test_dispatch_runs_one_ticket.py`, `test_drain_plan.py`, `test_dispatch_supervisor_verify_fix.py`, `test_dispatch_supervisor_finalize.py`, `test_drain_reads_the_ticket_tree.py` | 0 | 382 passed, before the commit |
| `tests/meta/`: `test_manifest_sync.py`, `test_ad3_ad4_import_linter.py`, `test_ad65_no_network_stack_imports.py`, `test_ad51_no_typer_rich.py`, `test_ad9_supervisor_no_control_channel.py`, `test_ticket_status_literals_stay_in_the_table.py`, `test_finding_remedy_reference_sync.py`, `test_public_contract.py`, `test_skf_domain_skill.py` | 0 | 502 passed |
| the repository's `tests/packaging/`: `test_dependency_completeness.py`, `test_containerfile_gates_present.py` | 0 | 92 passed |
| steward's `tests/meta/test_station_tests_trigger_map.py`, in `pyforge-guild`, with L declared at `:2085` | 0 | 69 passed |

`test_ad3_ad4_import_linter.py` exited 1 in its first run, `lint-imports not on PATH`: the command did not put the environment's `bin` on `PATH`. With it there, the run above. Steward's trigger-map test exited 1 on `e0b7c31b`, 3 failed, 66 passed: L was not in `ROOT_HANDOFF_INPUTS`.

Gates before the fix round:

| Command | Exit |
| --- | --- |
| `mutate.py`, which puts one part of the change back in a copy of the source and runs N, L and R, first run: 30 mutants | 2 of 30 not caught; `:143` and `:302` of N have the cases for them now |
| `mutate.py`, second run | 32 of 32 caught, each with exit 1 of the tests |
| `ruff check` and `ruff format --check` in `src/shared/packages/pyforge-marshal` | 0, 0 |
| `mypy src` in `src/shared/packages/pyforge-marshal` | 0, `no issues found in 212 source files` |
| `python scripts/deferred_work_check.py` | 2 with the row's first wording, `lacks a test node`; 0 now |
| `git merge-tree --write-tree w46b-marshal-5 w46b-marshal-4`, at `cd505b0c` and `bf14f25d` | 0 |
| `pandoc_check.py`, seeds 7 and 8: 2400 random bodies the gate permits, read again by `pandoc -f gfm` | 0; pandoc's reading ends in another line or a refused heading in 12, and in 10 after the fix round |

`docs-currency` pages whose `sources` name a file this Story changed: `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/how-to/monitor-the-fleet.md`, `docs/how-to/detect-concurrent-agent-activity.md`.

### The fix round

The findings are those of `/home/rxm7706/.cache/pyforge-w46/review-142-5/report.md`. "Before" is the source of `dfe32077` with this commit's tests, run by `red-dfe.sh`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-314, a verdict below the last review section | gate `:640`, `:729`, `:775` | N `:179`, 108 cases; `:87`, 6 cases; `:212`; R `:706`, 9 cases | before: 108, 6, 1 and 9 failed, `assert not True` in the 108; now: passed |
| MARSHL-CAP-314, one between two review sections, and one in a file with no review section or no `review` key | gate `:580`, `:729` | N `:194`; `:202`, 3 cases | before and now: passed; the mutants "a stray verdict with no review section" and "a stray verdict with no review key": exit 1, each with a failure of `:202` |
| C1, HTML in a review heading | gate `:550` | N `:143`, `## Re-review<br>round 2` and `## Re-review<sup>2</sup>` | before: 2 failed; now: passed |
| C2, the messages | gate `:477`, `:647`, `:753` | N `:408`, 11 cases; `:430`, 4 cases; `:331`, 3 cases; `:244`, 1 case; R `:608`, case `[J]` | before: 11, 4, 3, 1 and 1 failed; now: passed |
| C2 and C3, the message of a text nested too deep | gate `:481`, `:647` | N `:479`, 12 of 16 cases | before: 12 failed; now: passed |
| C3, `RecursionError` in the gate and in the drain | gate `:597` | N `:495`, 4 cases; `:502`, a drain of two stations | before: 5 failed, `RecursionError: maximum recursion depth exceeded`; now: passed, `MRS-DISP-074` for the first station and the second dispatched |
| C4, `RecursionError` of YAML | gate `:159` | N `:558`, case `[nested-too-deep]` | the mutant "yaml recursion as before": 1 failed; now: passed |

`store_fix.py`, exit 0: each tracked markdown file with a `status`, judged by the gate of `dfe32077` and by this one, as it stands and with `review: medium` or `review: none` put in where it has no `review` key, at its own status and as `built`.

```text
files with a status: {'other': 1371, 'plan': 2363, 'result': 28}
judged: {('other', 'as it stands'): 2742, ('other', 'review: medium'): 2742, ('other', 'review: none'): 2742, ('plan', 'as it stands'): 4725, ('plan', 'review: medium'): 4725, ('plan', 'review: none'): 4725, ('result', 'as it stands'): 56, ('result', 'review: medium'): 40, ('result', 'review: none'): 40}
answers that change: 4 in 1 files
```

The file is `story-a-landing-reuses-its-verified-verdict-when-only-plan.md`. Below its `## Review` stands a `## Review Triage Log` with the line `- verdict: PASS, no blocker; findings: ...`. With `review: none` put in it was permitted and is refused; with `review: medium` it is refused as before, with another reason; as it stands its answer is the same.

| Command | Exit | Last line |
| --- | --- | --- |
| `red-dfe.sh fix-red-n.txt`, N | 1 | 153 failed, 146 passed |
| `red-dfe.sh fix-red-r.txt`, R | 1 | 10 failed, 259 passed |
| N and R, on the source of `ffc340f0` | 0 | 568 passed |
| N, R, L and `tests/unit/`: `test_drain_plan.py`, `test_dispatch_runs_one_ticket.py`, `test_land_gate_reads_earlier_plans_live_tree.py`, `test_build_session_rules_render.py`, `test_dispatch_land_only_spec_gate_89_1.py`, `test_dispatch_harness_done.py`, `test_findings.py`, `test_dispatch_fleet.py` | 0 | 1037 passed |
| `tests/meta/`: `test_ad3_ad4_import_linter.py`, `test_ad65_no_network_stack_imports.py`, `test_ticket_status_literals_stay_in_the_table.py`, `test_finding_remedy_reference_sync.py`, `test_public_contract.py`, `test_skf_domain_skill.py`, `test_manifest_sync.py` | 0 | 276 passed |
| `mutate_all.sh`: N, R and L on 44 mutants, 12 of them of the fix round, each run stopped at its first failure | 0 | 44 caught; one mutant's text no longer matched the source in the first run and was corrected |
| `pixi lock --check`, pixi 0.85.0 | 0 | `Lock-file was already up-to-date`; the file's sha256 is the same before and after |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| `python scripts/deferred_work_check.py` | 0 | |
| `pixi run --frozen -e pyforge-guild ticket-trace-check` | 2 | `ok` for pyforge-marshal; one `fail`, for pyforge-steward: 5 ids a plan does not name, the first three of ticket 164.20 |
| `git merge-tree --write-tree w46b-marshal-5 w46b-marshal-4`, at `ffc340f0` and `982b225a` | 0 | |

### Not run or not verified

- `pyforge-marshal-test` and `pyforge-marshal-live-test`: not run, owed on the lead's go.
- The folder `tests/packaging/`: not run as a whole.
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`: not run.
- `preflight prove-row` for DW-marshal-142-1-3: not run. The row reads `already fixed`.
- `markdown-it-py` 4.3.0, which other environments of the lock hold: the tests ran on 4.2.0.
- No v7.3.0 build was dispatched: the tests write the result files themselves.
- The bodies in which pandoc reads otherwise are in `pandoc-7.txt` and `pandoc-8.txt`, and after the fix round in `pandoc-7b.txt` and `pandoc-8b.txt`.

## Follow-ups

- A code fence with no closing line, below the review section and in no list item or quote, hides a later round from marshal's land gate. src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py:565 leaves out every line of a fence, and markdown runs such a fence to the end of the file. So a file with a passing review, then `## Follow-ups` with that fence, then `## Re-review` with a failing line lands on the first review. The base of marshal Story 142.5 reads it the same way; where the closing line is indented four blanks, the base reads the fence as closed and refuses, and the gate now lands the file. Inside the last review section such a file is refused. Severity: low

## Review

Four rounds by one independent reviewer, who did not build the Story. The reports are in the scratch folder `review-142-5` of this effort.

- Round 1, on `dfe32077`, ended with FAIL (wording): no blocker or major fault in the code or the tests. A failed round below a new heading could land by the lead's design; four minor code faults and six wordings. The second part of this file answers them.
- Round 2, on `dfe32077..dc0b3c0e`, passed with four minor findings. The lead answered them in `10f91c5d`, and merged that commit before the reviewer had read it.
- Round 3 read `10f91c5d` and ended with FAIL (wording): the change of the gate is sound and no refused file lands now; one step of a message did not end the refusal, and six statements of this file, the ledger, the build fact and a test were false. The lead corrected each of them as the report gives it, in `90c40fa2`.
- Round 4 read `90c40fa2` and ended with FAIL (wording): the code, the tests and the build fact are sound, and one line number of the proof table was wrong. Under the operator's rule of 2026-12-24 for this effort, the lead corrected it and closed the review; the verdict below is the lead's under that rule, and no reviewer gave it.

| Finding of round 2 | What the lead did |
| --- | --- |
| 1, a heading of level 3 to 6 that reads as a verdict | refused as one of level 1 or 2 is: `core/dispatch_harness_done.py:567`. Over the 3,771 files of the store with a status, as they stand and with a `review` key of `medium` or `none` put in, no answer changes |
| 2, the step of the stray line's message | it says to take the line below the last review section away, the one step that ends the refusal |
| 3, an unclosed fence below the section | the item under `## Follow-ups` |
| 4, the comment on `MRS-DISP-074` | it names the text nested too deep |

The build fact in `_bmad/custom/bmad-agent-dev.toml` says the rule on lines below the last review section since the same commit.

- Verdict: PASS
