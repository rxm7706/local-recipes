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

Built on 2026-12-24 in the worktree of branch `w46-marshal`, on `dab3ff93`. Paths of code and tests are under `src/shared/packages/pyforge-marshal/`; `marshal/` stands for `src/pyforge/marshal/`.

## What the file says and how marshal reads it

**A blocked stop.** v7.3.0 leaves `status: blocked` with a `blocked_reason`: `.agents/skills/bmad-agent-dev/references/finalize.md:14`, `references/factory-contract.md:24-25`, `references/verify-review.md:27`. The two keys together are a build's own stop. The file's `baseline_revision` is not compared, because v7.3.0 keeps the first run's when a build resumes (`references/build.md:34`) and a stop before line 40 of that file records none. Marshal starts no session on a file that reads `blocked` (`marshal/cli/dispatch.py:3761`), so the status was written during the run that ends on it. A bare `status: blocked` with no reason stays no signal, as Story 51.11 set it.

**A failed review.** v7.3.0 defines no list of verdict words. `references/finalize.md:27` asks for "verdict" under `## Review`, and a review the build cannot finish or clear ends `blocked` (`references/review-gate.md:24`, `references/verify-review.md:27`), which the land gate refused already. So a failed review on a `built` file is one a reviewer or a build recorded in words, and "failed" reads so, for each line under `## Review` that is outside a closed code fence:

1. `FAIL`, `FAILED` or `FAILS` in capitals where a statement opens fails.
2. A `Verdict` label is decided by the first verdict word of its value, in any case. The words that fail are fail, reject, incomplete, blocked, sent back, not, changes requested and their forms.
3. `PASS` in capitals where a statement opens passes. Inside a sentence it says nothing, so a builder's answer clears no failed review.
4. `FAIL` in capitals inside a sentence, and "sent back", fail.

The newest of these lines by git blame decides, together with the headings of `## Review Triage Log` where a file has that section. Where one commit wrote several, one failure is enough. `PASS` and `FAIL` are the words the estate's reviewers write, read in the result files of steward Epic 172 and the plan of steward Story 171.1.

The reading has limits. A verdict in small letters with no `Verdict` label, or on the line after its label, is not read. A finding that quotes `FAIL` in capitals outside a code span is read as a failure until a later commit records a pass.

**The `review` key** holds the level that ran (`references/finalize.md:20`; the levels are in `customize.toml`), so it states no verdict. It says whether a record is owed: v7.3.0 writes `## Review` for every level but `none`. The gate refuses a file whose key names another level and that has no `## Review` section. This refusal is the builder's reading of the Story's "from the `review` key and the `## Review` heading"; the `verify` line does not ask for it.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-267, a v7.3.0 file that reads `blocked` and has no commit is read as blocked | `marshal/core/dispatch_harness_done.py:357`; `marshal/dispatch_supervisor/__main__.py:924` | `tests/unit/test_dispatch_reads_the_v7_3_0_result_file.py:133`, the supervisor run over an exited session in real git, with edits kept and with none, with the finalize switch on and off | source reverted: 4 failed, `assert 'stopped_externally' == 'blocked'`; with the change: passed |
| the finalize sequence commits the leftover first | `marshal/dispatch_supervisor/__main__.py:1013`, `:1023`, `:3080` | the two `finalize-on` cases of the same test; `:173`, a push that failed; `:158`, an earlier build's plan | source reverted: each failed with `stopped_externally`; with the change: passed, one `dispatch-blocked` in each journal |
| the baseline is not compared, and a stop that recorded none counts | `marshal/dispatch_supervisor/__main__.py:924` | `:233` of the same file; `tests/unit/test_dispatch_runs_one_ticket.py:330`, on the file the store's own `tickets.py mark --blocked` wrote | source reverted: 4 failed; with the change: passed |
| MARSHL-REQ-267, a failed review under `## Review` stops the land gate | `marshal/core/dispatch_harness_done.py:515`, `:540`, `:584` | the same file, `:292` (14 forms), `:319`, `:342`, `:360`, `:366`; `tests/unit/test_dispatch_runs_one_ticket.py:304`, a dispatch of a built ticket; `tests/unit/test_drain_plan.py:1241`, the drain plan | source reverted: the gate permitted each failed review; with the change: `MRS-DISP-063`, no landing |
| a review that did not fail lands | the same | the same file, `:314` (9 forms), and the passing cases of the two tests above | passed before and after |
| MARSHL-CAP-314, the `review` key | `marshal/core/dispatch_harness_done.py:621` | the same file, `:401` | source reverted: failed; with the change: passed |
| the tests that hold a plan's reading pass unchanged | `git diff dab3ff93 -- tests/unit/test_dispatch_supervisor_blocked_halt.py tests/unit/test_dispatch_land_only_spec_gate_89_1.py tests/unit/test_dispatch_harness_done.py tests/unit/test_ticket_dispatch_readers.py tests/unit/test_dispatch_supervisor_main_loop.py` | the five modules, in the suite below | no line of the five changed; all passed |
| each part of the change is held by a test | the two modules | 24 copies of the source with one change each, run against three test modules | each copy failed at least one test; the unchanged copy: 73 passed |
| the store reads as it did | the gate over every plan and result file of `_bmad-output/program-pyforge`, judged as `built`, before and after the change | `corpus.py` in the lane's scratch folder | 2356 plans and 7 result files read; two readings changed, each to a refusal: steward Stories 171.1 and 172.2, whose newest recorded review is a FAIL and which landed |
| marshal's two suites exit 0 | the committed tree of `dc0d10a2` and the deferral row's commit after it | `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`; `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` | exit 0: 14104 passed, 17 skipped, then 27 passed, 4 skipped; exit 0: 722 passed |
| steward's trigger map | the same tree | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0: 69 passed |
| lint and types | the same tree | `pixi run --frozen -e pyforge-guild lint-types` | exit 0 |
| detectors | the same tree | `pixi run --frozen -e pyforge-guild detectors-ci` | exit 1, on `docs-currency` alone. This Story made two pages stale: `docs/reference/roadmap.md`, by its status and its deferral row, and `docs/how-to/detect-concurrent-agent-activity.md`, which names the supervisor's file as a source and whose text the change leaves true. `docs/how-to/presentation-deck.md` and `docs/explanation/the-tier-model-and-data-flow.md` name `docs/foundry/capability-id-map.yaml`, which `dab3ff93` changed. All four are left to the lead |

What the change does beyond the `verify` line: `blocked_reason` is read when it is written with no quotes, which `marshal status` shows too; and the lines of a file under a provenance banner are numbered as git numbers them, where the gate had dated a `## Review Triage Log` heading by another line's commit (no plan of the store carries a banner).

Not run: a live dispatch, which the epic's Boundaries exclude. The full `pr-preflight`, `spec_surface_check.py` and the roadmap's regeneration are the lead's. DW-marshal-142-1-1 holds a gap found here and not fixed: marshal's verification binds to a section a v7.3.0 file does not have.

## Review
