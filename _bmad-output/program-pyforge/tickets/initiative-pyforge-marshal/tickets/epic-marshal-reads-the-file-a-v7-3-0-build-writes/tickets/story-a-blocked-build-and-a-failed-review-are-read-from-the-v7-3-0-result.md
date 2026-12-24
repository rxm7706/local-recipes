---
title: "a blocked build and a failed review are read from the v7.3.0 result file"
ticket: 1
status: in-progress
deferred:
  - summary: "Marshal's verification binds to a `## Verification` section with a `**Commands:**` list, and a v7.3.0 result file has neither, so a v7.3.0 build that ends `built` is refused with MRS-GATE-010."
    evidence: "2026-12-24, read in the code and probed, not seen in a dispatch. On a ticket the binding reads the worktree's plan or result file (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:792`). v7.3.0 names the section `## Verification & AC Proof` and writes a table there (`.agents/skills/bmad-agent-dev/references/finalize.md:26`), and the reader matches the whole line `## Verification`. For the result file of steward Story 172.2, `parse_success_signal` returned `None` and `dispatch_prelaunch.spec_binding_findings` returned MRS-GATE-010. Neither Story 142.1 nor 142.2 names this reading. What a v7.3.0 file binds to is a requirement question (marshal Story 139.2 bound the verification to the plan's own commands), and Story 142.1 did not decide it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_binding.py:54"
    severity: high
---

# 142.1 result

Built on 2026-12-24 in the worktree of branch `w46-marshal`, on `dab3ff93`. The first build (`dc0d10a2` to `adc29fdb`) was sent back: its land gate read a review's verdict out of prose, and the review showed that reading wrong in both directions. A second build replaced it, and this file describes the code after that. Paths of code and tests are under `src/shared/packages/pyforge-marshal/`; `marshal/` stands for `src/pyforge/marshal/`, and `references/` for `.agents/skills/bmad-agent-dev/references/`.

## What the file says and how marshal reads it

**A blocked stop.** v7.3.0 leaves `status: blocked` with a `blocked_reason` (`references/finalize.md:14`, `references/factory-contract.md:24-25`, `references/verify-review.md:27`). In a `-result.md` with no `## Auto Run Result`, the two keys together are a build's own stop. The file's `baseline_revision` is not compared, because v7.3.0 keeps the first run's when a build resumes (`references/build.md:34`) and a stop before that line records none. Marshal starts no session on a file that reads `blocked` (`marshal/cli/dispatch.py:3761`), so the status was written during the run that ends on it. A `status: blocked` with no reason stays no signal, as Story 51.11 set it. The reason is read as YAML reads it, so a block of indented lines is a reason and `null` is none; a sentence YAML cannot read, such as one with a colon in it, is read as it is written.

Every other file is read as before this Story: a plan's block is this run's only when its `## Auto Run Result` names this run's baseline.

**A review's verdict.** v7.3.0 asks for a "verdict" under `## Review` (`references/finalize.md:27`) and defines no words for it. So the gate reads no prose. The rule, by the lead's design for the second build:

1. A verdict is a line that is exactly `Verdict: PASS` or `Verdict: FAIL`, after an optional list marker (`- ` or `* `) and within optional `**`. Blanks after it are allowed. No other wording, case or position is a verdict.
2. It is read in each section whose level-2 heading opens with the word `Review`, up to the next level-2 heading and outside code fences. A fence that never closes runs to the end of the file. `## Review (round 2)` is such a section; `## Reviewers`, `## Re-review` and `## Review Triage Log` are not.
3. The last verdict line of the file decides. Git blame dates none of them.
4. Where the `review` key names a level other than `none` (`references/finalize.md:20`; the levels are in the skill's `customize.toml`), a file with no verdict line is refused, under a code of its own, `MRS-DISP-074`. An empty `## Review` is refused so. A last `FAIL` is refused under `MRS-DISP-063`, and a last `PASS` permits. A file whose key names no level owes no verdict, and a last `FAIL` refuses it too.
5. A `## Review Triage Log`, an earlier build's record, is read by the code of `dab3ff93`. Both readings must permit, so no line under `## Review` clears a log whose latest entry failed.

`_bmad/custom/bmad-agent-dev.toml:45` tells a build that ran a review to end its `## Review` section with the line, and when to write each of the two.

**What the rule leaves open.**

- A failure in any other form is not read. After a `Verdict: PASS`, a later `Verdict: FAIL, two defects are open`, or a `Verdict: FAIL` under `## Re-review`, leaves the file permitted. The second is case E2 of the review's `gate.py`, the one case of that script that reads now as it did there.
- v7.3.0 writes its status into an existing `-plan.md` (`references/factory-contract.md:24`). A build that stops blocked there, with no `## Auto Run Result`, completes as stopped from outside, as before this Story.
- The gate runs where a dispatch lands without a session (`marshal/cli/dispatch.py:3674`) and in the drain plan (`marshal/cli/drain_plan.py:408`). The supervisor's own landing after a build reads no review record, before and after this Story.

**Steward Stories 171.1 and 172.2.** Their records hold verdicts in prose and no verdict line. 171.1's plan has no `review` key and 172.2's result file reads `review: none`, so neither owes one, and the gate permits both, as it did at `dab3ff93`. Both read `done`.

## Verification & AC Proof

"On the first head" is the source of `adc29fdb` and "on the base" that of `dab3ff93`, each under the tests of this commit: the three modules `tests/unit/test_dispatch_reads_the_v7_3_0_result_file.py` (T1), `tests/unit/test_dispatch_runs_one_ticket.py` (T2) and `tests/unit/test_drain_plan.py` (T3), the 180 tests that `-k "v7_3_0 or result_file or tickets_py"` selects.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| the three runs | `marshal/core/dispatch_harness_done.py`, `marshal/dispatch_supervisor/__main__.py`, `marshal/cli/dispatch.py`, `marshal/cli/drain_plan.py` | `redgreen.sh` in the lane's scratch folder | on the first head exit 1: 156 failed, 24 passed; on the base exit 1: 165 failed, 15 passed; on this source exit 0: 180 passed |
| MARSHL-REQ-267, a v7.3.0 file that reads `blocked` and has no commit is read as blocked | `marshal/core/dispatch_harness_done.py:374`; `marshal/dispatch_supervisor/__main__.py:881`, `:933` | T1 `:136`, the supervisor run over an exited session in real git, with edits kept and with none, with the finalize switch on and off | on the base: 4 failed, `assert 'stopped_externally' == 'blocked'`; now: passed |
| the finalize sequence commits the leftover first | `marshal/dispatch_supervisor/__main__.py:1021`, `:1031`, `:3088` | the two `finalize-on` cases of the same test; T1 `:176`, a push that failed; T1 `:161`, an earlier build's plan | on the base: each failed with `stopped_externally`; now: passed |
| a stop marshal could not commit is no blocked run (review finding 8) | `marshal/dispatch_supervisor/__main__.py:1027` | T1 `:195`; the review's mutant, `except VcsCommandError: return True` | the mutant passed the 343 tests the review ran it against, and fails this one, `assert 'blocked' == 'stopped_externally'`. The test passes on the first head and the base, since only the mutant is wrong |
| the baseline is not compared, and a stop that recorded none counts | `marshal/dispatch_supervisor/__main__.py:933` | T1 `:259`; T2 `:340`, on the file the store's own `tickets.py mark --blocked` wrote | on the base: 4 failed; now: passed |
| a plan's block reads as at the base (review finding 7, `reg.py`) | `marshal/dispatch_supervisor/__main__.py:933` | T1 `:312` | on the first head: another run's block and a block with no `## Auto Run Result` read as this run's; on the base and now: passed |
| each form of `blocked_reason` (review finding 9) | `marshal/core/dispatch_harness_done.py:140`, `:374` | T1 `:283` (7 forms), `:297` (5 forms of null) | on the first head: the four forms over more than one line and each null failed; now: passed |
| MARSHL-REQ-267, a failed review under `## Review` stops the land gate | `marshal/core/dispatch_harness_done.py:508`, `:558` | T1 `:371`, `:525`; T2 `:313`, a dispatch of a built ticket; T3 `:1249`, the drain plan | on the base: the gate permitted each; now: `MRS-DISP-063`, no landing |
| prose is no verdict (review findings 1, 3, 5 and 6) | `marshal/core/dispatch_harness_done.py:445` | T1 `:448`, the 61 lines of the review's `probe_lines.py`, each alone, after a passing line and after a failing one; T1 `:478`, 18 near misses | on the first head: each of the 61 failed on what the gate decided; now: passed |
| the cases of the review's `gate.py` (review finding 4 with them) | `marshal/core/dispatch_harness_done.py:508`, `:606` | T1 `:503` (A, A2, A3, B, C, C2, D, D2, G, H, K), `:520` (I, J), `:525` (E), `:551` (E2) | on the first head: each but E2 failed; now: passed |
| MARSHL-CAP-314, the `review` key: a file that owes a verdict and holds none is refused under its own code | `marshal/core/dispatch_harness_done.py:477`, `:606`; `marshal/cli/dispatch.py:511`, `:527`, `:3697`; `marshal/cli/drain_plan.py:416`; `marshal/core/verdict.py:1282` | T1 `:583`, `:591`, `:600`; T2 `:313` and T3 `:1249`, their `prose` and `empty` cases; `tests/meta/test_public_contract.py` | on the base: permitted; now: `MRS-DISP-074` in the finding, the journal and the plan |
| where a line is read, and which decides | `marshal/core/dispatch_harness_done.py:444`, `:446`, `:508` | T1 `:525`, `:537` (git), `:551`, `:560`, `:570`, `:578` | passed |
| a failed log is cleared by no line under `## Review` (review finding 2, `reg.py`) | `marshal/core/dispatch_harness_done.py:558` | T1 `:623`, `:629`, `:638` | on the first head: permitted; on the base: refused; now: refused |
| a build is told to write the line | `_bmad/custom/bmad-agent-dev.toml:45`; `docs/governance/bmad-override-dispositions.toml`, row `agent-dev-facts` | `tests/unit/test_build_session_rules_render.py:129` renders the build session and gives the gate the two lines it is told to write; `:170`, its `the review verdict line` case; `pixi run --frozen -e pyforge-guild bmad-override-check` | without the fact: 12 of the module's 16 failed; with it: passed; the check: exit 0, 8 overrides, 37 rows. It asked for `pixi run --frozen -e pyforge-guild bmad-setup` first, which changed no tracked file |
| the tests that hold a plan's reading pass unchanged | `git diff dab3ff93 -- tests/unit/test_dispatch_supervisor_blocked_halt.py tests/unit/test_dispatch_land_only_spec_gate_89_1.py tests/unit/test_dispatch_harness_done.py tests/unit/test_ticket_dispatch_readers.py tests/unit/test_dispatch_supervisor_main_loop.py` | the five modules, in the suite below | the diff is empty; all passed |
| the store reads as it did | the base's reader and this one over every file of `_bmad-output/program-pyforge` with a status | `corpus.py` in the lane's scratch folder | 3214 files, 6 of them result files: the same status, the same blocking condition and, judged under each of five statuses and none, the same gate. With real git blame, the 133 files with a level-2 heading that begins `Review`, the log's own aside, read as at the base; the two the first build had changed, steward Stories 171.1 and 172.2, are permitted again |
| each part of the change is held by a test | the four modules | `mut.py` in the lane's scratch folder: 33 copies of the source with one change each, run against T1, T2 and T3 | each copy failed a test; the unchanged copy: 180 passed |
| marshal's two suites exit 0 | the tree of `6108b461` | `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`; `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` | exit 0: 14232 passed, 17 skipped, then 27 passed, 4 skipped; exit 0: 726 passed. A run before it, on `7b640c60` and beside the 34 mutant runs, was exit 1 on `test_real_marshal_mcp_answers_initialize_and_lists_exactly_the_tool_specs`, whose server had timed out, and on the two tests of `tests/meta/test_skf_domain_skill.py` that `6108b461` answers |
| steward's trigger map | the same tree | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0: 69 passed |
| lint and types | the same tree | `pixi run --frozen -e pyforge-guild lint-types` | exit 0 |
| detectors | the same tree | `pixi run --frozen -e pyforge-guild detectors-ci` | exit 1, on `docs-currency` alone. This Story made seven pages stale: `docs/reference/roadmap.md`, by its status and its deferral row, and six that name a file it changed as a source: `docs/how-to/detect-concurrent-agent-activity.md`, `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/judgement-vocabulary.md` and `docs/reference/story-spec-flag-block.md`. `docs/how-to/presentation-deck.md` and `docs/explanation/the-tier-model-and-data-flow.md` name `docs/foundry/capability-id-map.yaml`, which `dab3ff93` changed. All nine are left to the lead |

Of the 156 failures on the first head, 127 are of what marshal decided. Nineteen are of the name the refusal gives a failing line, which now carries its section's heading, seven of the refusal's wording, and three of the new code.

What the change does beyond the `verify` line. `blocked_reason` is read in each form above wherever marshal reads it, in a plan and in `marshal status` too; no file of the store reads differently for it. A plan that an earlier build left with `## Auto Run Result` and this run's baseline completes as `blocked` with the finalize switch on, where it completed as stopped from outside: marshal had committed it before it read the stop. The refusal of a failed review tells the operator to record a passing one, and one comment each in `marshal/cli/dispatch.py` and `marshal/core/verdict.py` keeps the lines the compiled skill cites where they were.

The first build had also numbered the lines of a file under a provenance banner as git numbers them. The second took that back, because the reading of a `## Review Triage Log` was to stay as at `dab3ff93`: under a banner the gate dates a log heading by another line's commit. None of the store's 3743 Markdown files opens with a banner.

Not run: a live dispatch, which the epic's Boundaries exclude. The full `pr-preflight`, `spec_surface_check.py` and the roadmap's regeneration are the lead's. DW-marshal-142-1 holds a gap found here and not fixed: marshal's verification binds to a section a v7.3.0 file does not have. The first build wrote that row by hand as DW-marshal-142-1-1. The `deferred:` entry above replaced it, and `scripts/deferred_work_intake.py --fix --project marshal` minted the row; the script derives an id from the Story and takes none.

## Review
