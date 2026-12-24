---
title: "a blocked build and a failed review are read from the v7.3.0 result file"
ticket: 1
status: in-progress
deferred:
  - summary: "Marshal's verification binds to a `## Verification` section with a `**Commands:**` list, and a v7.3.0 result file has neither, so a v7.3.0 build that ends `built` is refused with MRS-GATE-010."
    evidence: "2026-12-24, read in the code and probed, not seen in a dispatch. On a ticket the binding reads the worktree's plan or result file (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:792`). v7.3.0 names the section `## Verification & AC Proof` and writes a table there (`.agents/skills/bmad-agent-dev/references/finalize.md:26`), and the reader matches the whole line `## Verification`. For the result file of steward Story 172.2, `parse_success_signal` returned `None` and `dispatch_prelaunch.spec_binding_findings` returned MRS-GATE-010. Neither Story 142.1 nor 142.2 names this reading. What a v7.3.0 file binds to is a requirement question (marshal Story 139.2 bound the verification to the plan's own commands), and Story 142.1 did not decide it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_binding.py:54"
    severity: high
  - summary: "A v7.3.0 build that stops blocked while its Story still has an earlier build's `-plan.md` completes as stopped from outside: v7.3.0 writes its status into the existing plan, and marshal reads a blocked stop without `## Auto Run Result` from a `-result.md`."
    evidence: "2026-12-24, read in the code and run as a probe, not seen in a dispatch. v7.3.0 writes `status: blocked` with `blocked_reason` to `<stem>-result.md` or the existing `*-plan.md` (`.agents/skills/bmad-agent-dev/references/factory-contract.md:24`), and its skill folder does not name `## Auto Run Result`. In a file with no such heading, `_blocked_halt_reason` reads the reason where the ticket's file is a `-result.md` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:934`) and gives no signal for a plan (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:936`). The supervisor, run over an exited session that had left such a plan in real git, completed with `stopped_externally`, with the finalize switch on and off; over the same text in a `-result.md` it completed with `blocked`. By the lead's design for marshal Story 142.1 a plan's block reads as it did before that Story, so the Story records this limit and changes no code for it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:934"
    severity: medium
---

# 142.1 result

Built on 2026-12-24 in the worktree of branch `w46-marshal`, on `dab3ff93`, in three passes. The first (`dc0d10a2` to `adc29fdb`) read a review's verdict out of prose and failed its review. The second (`56680d91` to `03613a99`) read one exact line instead. The third (from `67fe3424`) changed which headings open a review section, and made a malformed verdict line a refusal. This file describes the code after the third. Paths of code and tests are under `src/shared/packages/pyforge-marshal/`; `marshal/` stands for `src/pyforge/marshal/`, and `references/` for `.agents/skills/bmad-agent-dev/references/`.

## What the file says and how marshal reads it

**A blocked stop.** v7.3.0 leaves `status: blocked` with a `blocked_reason` (`references/finalize.md:14`, `references/factory-contract.md:24-25`). In a `-result.md` with no `## Auto Run Result`, marshal reads the two keys together as the build's own stop. It does not compare the file's `baseline_revision`: v7.3.0 keeps the first run's value when a build resumes (`references/build.md:34`), and marshal refuses to relaunch a ticket whose file reads `blocked` (`marshal/cli/dispatch.py:3761`). A `status: blocked` with no reason is no signal. The reason is read as YAML reads it, a block of indented lines too, and `null` is none. A plan's block is read by its `## Auto Run Result` and this run's baseline.

**A review's verdict.** v7.3.0 asks for a "verdict" under `## Review` (`references/finalize.md:27`) and defines no words for it. The rule is the lead's design:

1. A verdict is a line that is exactly `Verdict: PASS` or `Verdict: FAIL`, after an optional list marker (`- ` or `* `) and within optional `**`. Blanks after it are allowed.
2. It is read in the review sections. A review section is one whose level-2 heading holds the whole word `review`, in any letter case and anywhere in the heading, and it runs to the next level-2 heading. `## Review (round 2)`, `## Re-review`, `## Second review` and `## Code Review` open one; `## Reviewers`, `## Reviewer files`, `## Preview` and an earlier build's `## Review Triage Log` do not. Lines inside code fences are left out, and a fence that is not closed runs to the end of the file.
3. The last verdict line across the review sections, in document order, decides: `FAIL` refuses under `MRS-DISP-063`, `PASS` permits.
4. A line there that begins `Verdict:`, after an optional list marker and optional `**`, and is neither exact form is malformed. It refuses the file under `MRS-DISP-074`, beside a passing line, a failing line or none, and the message quotes the line (the last, where there are several) and gives the two forms.
5. Where the `review` key names a level other than `none`, a file with no verdict line is refused, under `MRS-DISP-074` too. A file whose key names no level owes no verdict; a last `FAIL` and a malformed line refuse it as well.
6. The latest entry of a `## Review Triage Log` that failed refuses the file under `MRS-DISP-063`, and a passing line in a review section does not clear it. A malformed line beside it is quoted in the same message.

`_bmad/custom/bmad-agent-dev.toml:45` tells a build that ran a review to end its `## Review` section with the line, when to write each of the two, and to begin no other line of a review section with `Verdict:`.

**Failed reviews the gate still permits.** Each was run after a `## Review` with `- Verdict: PASS`, and the file was permitted:

- a `FAIL` on a line that does not begin `Verdict:` in that spelling and place: `- verdict: FAIL`, `- VERDICT: FAIL`, `- **Verdict**: FAIL`, a quoted, numbered or indented one, a table cell, a level-3 heading, and prose such as `- Failed: two confirmed defects are open` (T1 `:459`, `:521`);
- a `- Verdict: FAIL` under a level-2 heading without the whole word, `## Reviews` and `## Rereview` among them (T1 `:623`), and, after such a heading, under `### Re-review` or a `Re-review` underlined with dashes (`probe_open.py` in the lane's scratch folder).

The gate is called where a dispatch lands without a session (`marshal/cli/dispatch.py:3674`) and in the drain plan (`marshal/cli/drain_plan.py:408`). The supervisor's own landing after a build does not call it.

**Five earlier plans now read as refused.** Over the 3214 files of `_bmad-output/program-pyforge` that have a status, judged by their own status and as `built`, the gate decides as at `dab3ff93` but for five steward plans, Stories 101.1, 103.4, 109.2, 109.3 and 124.1. Each reads `done`, has no `review` key, and holds prose that begins `Verdict:` in a review section, such as `Verdict: passed after one fix.` The gate permitted them at `dab3ff93` and refuses them now, by rule 4. They were not edited.

**Steward Stories 171.1 and 172.2.** Neither holds a line that begins `Verdict:` in a review section. 171.1's plan has no `review` key and 172.2's result file reads `review: none`, so the gate permits both, as at `dab3ff93`. Both read `done`.

**Two limits recorded as deferrals**, in the frontmatter above. `scripts/deferred_work_intake.py --fix --project marshal` minted both rows and chose their ids.

- `DW-marshal-142-1`: marshal's verification binds to a section a v7.3.0 result file does not have.
- `DW-marshal-142-1-2`: a v7.3.0 build that stops blocked while its Story still has an earlier build's `-plan.md` completes as stopped from outside (`marshal/dispatch_supervisor/__main__.py:934`).

## Verification & AC Proof

T1 is `tests/unit/test_dispatch_reads_the_v7_3_0_result_file.py`, T2 `tests/unit/test_dispatch_runs_one_ticket.py`, T3 `tests/unit/test_drain_plan.py`. "Base" is the source of `dab3ff93` and "second pass" that of `03613a99`, each under the tests of `489281af`. The runs are `redgreen.sh` in the lane's scratch folder, `python -m pytest` over T1, T2 and T3 with `-k "v7_3_0 or result_file or tickets_py"`:

- base: exit 1, 210 failed, 14 passed. Some of these fail because the base's verdict has no `refusal_code`, so a row below names a base result where the assertion shows what marshal decided.
- second pass: exit 1, 99 failed, 125 passed. In 85 the gate permitted the file (`assert not True`), in 4 the dispatch or the drain plan did, and in 10 the refusal did not quote the line.
- this source: exit 0, 224 passed.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-267, a v7.3.0 file that reads `blocked` and has no commit is read as blocked | `marshal/core/dispatch_harness_done.py:374`; `marshal/dispatch_supervisor/__main__.py:881`, `:933`, `:1021`, `:3088` | T1 `:136`, the supervisor over an exited session in real git, with edits kept and with none, with the finalize switch on and off; `:176`, a push that failed; `:259`, three baselines; T2 `:342`, on the file `tickets.py mark --blocked` wrote | base: 9 failed, with `assert 'stopped_externally' == 'blocked'` or a reading of `(None, False)`; now: passed |
| MARSHL-REQ-267, a failed review under `## Review` stops the land gate | `marshal/core/dispatch_harness_done.py:540`, `:586` | T2 `:315`, a dispatch of a built ticket; T3 `:1251`, the drain plan; their `failed` cases | base: the ticket landed (`assert [] == ['MRS-DISP-063']`) and the plan would land it (`assert ['22-7-fleet'] == []`); now: `MRS-DISP-063`, no landing |
| which heading opens a review section | `marshal/core/dispatch_harness_done.py:445`, `:515` | T1 `:651`, 13 headings that do; `:623`, 8 that do not; T2 and T3, their `re-review` cases | second pass: 8 of the 13 failed, `## Re-review`, `## Second review` and `## Code Review` among them, and T2 and T3 landed the file; now: passed |
| a malformed verdict line refuses | `marshal/core/dispatch_harness_done.py:447`, `:553`, `:624`, `:647` | T1 `:490`, 52 lines, each before and after a passing and a failing line and alone; `:498`, `:567`, `:662`, `:680`, `:703`, `:713`, `:740`, `:747`; T2 and T3, their `malformed` cases | second pass: 89 cases failed, T2's and T3's among them, which landed the file; now: passed, `MRS-DISP-074` |
| an exact line is still read, and a line that does not begin as a verdict is not | `marshal/core/dispatch_harness_done.py:446`, `:540` | T1 `:380`, `:459`, `:521`, `:583`, `:588`, `:600` | second pass and now: passed |
| lines inside a code fence are not read | `marshal/core/dispatch_harness_done.py:515` | T1 `:671`, 5 fences, a malformed line in each too | second pass and now: passed |
| MARSHL-CAP-314, the `review` key | `marshal/core/dispatch_harness_done.py:482`, `:637`; `marshal/cli/dispatch.py:511`, `:527`, `:3697`; `marshal/cli/drain_plan.py:416` | T1 `:542`, `:686`, `:694`, `:703`; T2 and T3, their `prose` cases, and T2's `empty` | base: T2 and T3 landed the file; now: `MRS-DISP-074` in the finding, the journal and the plan |
| a failed log is not cleared from a review section | `marshal/core/dispatch_harness_done.py:586` | T1 `:734`, `:740`, `:747`, `:757` | now: passed |
| a plan's block is read by its `## Auto Run Result` | `marshal/dispatch_supervisor/__main__.py:933` | T1 `:312` | base and now: passed |
| the reason's forms, and a stop marshal could not commit | `marshal/core/dispatch_harness_done.py:140`; `marshal/dispatch_supervisor/__main__.py:1027` | T1 `:283`, `:290`, `:297`, `:195` | base: 7 of 7 forms and 4 of 5 nulls failed; now: passed |
| the tests that hold a plan's reading pass unchanged | `git diff --stat dab3ff93 --` over `test_dispatch_supervisor_blocked_halt.py`, `test_dispatch_land_only_spec_gate_89_1.py`, `test_dispatch_harness_done.py`, `test_ticket_dispatch_readers.py` and `test_dispatch_supervisor_main_loop.py`, all in `tests/unit/` | the five modules, in marshal's two suites below | the diff is empty; passed |
| a build is told what the gate reads | `_bmad/custom/bmad-agent-dev.toml:45` | `tests/unit/test_build_session_rules_render.py:129`, which renders the build session and gives the gate the two lines it is told to write | with this source and the settings text of `03613a99`: exit 1, 1 failed, 15 passed; now: exit 0, 16 passed |
| the store's own files | the gates of `dab3ff93`, `03613a99` and this source, with git's blame for the 192 files that have a review section and one commit for every line of the others | `corpus.py` in the lane's scratch folder | the five plans named above changed, from permitted to refused |
| one change at a time | 53 copies of the source with one change each, the mutant of the first review among them | `mut.py` in the lane's scratch folder, T1, T2 and T3 with the `-k` above | each copy failed a test; the unchanged copy: 224 passed |

The checks, on `7f137c94` but for the first, each read from its exit code:

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, a first run on `df257c50`, whose source is the same: exit 1, 1 failed, 14273 passed, 17 skipped. `tests/unit/test_mcp_story_103.py::test_probe_server_maps_an_unexpected_exception_to_bad_reply_and_still_stops` failed with `invalid literal for int() with base 10: ''`. It waits for a file its child process writes to exist, not to be written, and the machine was under load. This Story changes neither that test nor its module.
- `pixi run --frozen -e pyforge-guild detectors-ci`: exit 1, on `docs-currency` alone, for nine pages. Six name a file this Story changed among their sources: `docs/how-to/detect-concurrent-agent-activity.md`, `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/judgement-vocabulary.md` and `docs/reference/story-spec-flag-block.md`. `docs/reference/roadmap.md` is generated from the ticket tree. `docs/how-to/presentation-deck.md` and `docs/explanation/the-tier-model-and-data-flow.md` name `docs/foundry/capability-id-map.yaml`, which `dab3ff93` changed. All nine are left to the lead.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, the second run: exit 0, 14274 passed, 17 skipped, then 27 passed, 4 skipped.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, 728 passed.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`: exit 0, 69 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild bmad-override-check`: exit 0, 8 overrides, 37 disposition rows.

Also changed, beyond the `verify` line. A plan with `## Auto Run Result` and this run's baseline completes as `blocked` with the finalize switch on (T1 `:161`), where at `dab3ff93` it completed as stopped from outside. `blocked_reason` is read in the forms of T1 `:283` in a plan too, since the reader takes the text alone. `MRS-DISP-063` for a failed review now tells the operator to record a passing one.

Not run: a live dispatch, which the epic's Boundaries exclude, the full `pr-preflight`, `spec_surface_check.py` and the roadmap's regeneration, which are the lead's. Not tested: the plans and result files of other worktrees under the new rules. A level-2 heading underlined with dashes, which the gate does not read as a heading, was probed and has no test in the suite.

## Review
