---
title: "a blocked build and a failed review are read from the v7.3.0 result file"
ticket: 1
status: done
deferred:
  - summary: "Marshal's verification binds to a `## Verification` section with a `**Commands:**` list, and a v7.3.0 result file has neither, so a v7.3.0 build that ends `built` is refused with MRS-GATE-010."
    evidence: "2026-12-24, read in the code and probed, not seen in a dispatch. On a ticket the binding reads the worktree's plan or result file (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:792`). v7.3.0 names the section `## Verification & AC Proof` and writes a table there (`.agents/skills/bmad-agent-dev/references/finalize.md:26`), and the reader matches the whole line `## Verification`. For the result file of steward Story 172.2, `parse_success_signal` returned `None` and `dispatch_prelaunch.spec_binding_findings` returned MRS-GATE-010. Neither Story 142.1 nor 142.2 names this reading. What a v7.3.0 file binds to is a requirement question (marshal Story 139.2 bound the verification to the plan's own commands), and Story 142.1 did not decide it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/spec_binding.py:54"
    severity: high
  - summary: "A v7.3.0 build that stops blocked while its Story still has an earlier build's `-plan.md` completes as stopped from outside: v7.3.0 writes its status into the existing plan, and marshal reads a blocked stop without `## Auto Run Result` from a `-result.md`."
    evidence: "2026-12-24, read in the code and run as a probe, not seen in a dispatch. v7.3.0 writes `status: blocked` with `blocked_reason` to `<stem>-result.md` or the existing `*-plan.md` (`.agents/skills/bmad-agent-dev/references/factory-contract.md:24`), and its skill folder does not name `## Auto Run Result`. In a file with no such heading, `_blocked_halt_reason` reads the reason where the ticket's file is a `-result.md` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:934`) and gives no signal for a plan (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:936`). The supervisor, run over an exited session that had left such a plan in real git, completed with `stopped_externally`, with the finalize switch on and off; over the same text in a `-result.md` it completed with `blocked`. By the lead's design for marshal Story 142.1 a plan's block reads as it did before that Story, so the Story records this limit and changes no code for it."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py:934"
    severity: medium
  - summary: "The land gate's reading of a review's verdict departs from how markdown reads a file in six forms, and a plan's `blocked_reason` reads differently from before Story 142.1 in three"
    evidence: "2026-12-24, found by the second independent review of Story 142.1 with its probes, on commit 800a96c9; no tracked file holds any of these forms (the review's store check over 3,714 tracked files found no reading that differs from the base). Looser than the rule: an inner code fence indented eight blanks closes the outer fence, so a quoted `- Verdict: PASS` inside a fence decides; a fence line indented four blanks opens a fence that hides a later `## Re-review` whose closing line is FAIL; a level-1 heading or an underlined level-2 heading after a failing verdict does not end the section, so a passing line below it decides; a review heading inside an HTML comment is read; an empty or null `review` key owes nothing, as `none` does. Stricter than the rule: a verdict line whose list marker is `+ ` or `1. ` is refused, and the heading `## The review_model key` opens a review section. A plan's `blocked_reason` reads differently from the base dab3ff93 in three forms: an indented key under another key was read and is not, an unquoted sentence was not read and is, and `null` was read as that word and is read as nothing. A later round on the lane branch drafted fixes for the fences, the underscore and the plan's reading; it was not landed, because its fence rule let through two shapes that 800a96c9 refuses."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py:454"
    severity: medium
---

# 142.1 result

Built on 2026-12-24 in the worktree of branch `w46-marshal`, on `dab3ff93`, in four passes. The first (`dc0d10a2` to `adc29fdb`) read a review's verdict out of prose and failed its review. The second (`56680d91` to `03613a99`) read one exact line instead. The third (`67fe3424` to `937dc80b`) read it in more headings and refused a malformed one. The fourth (from `f7425349`) reads the line that ends the last review section, in a file with the `review` key. This file describes the code after the fourth. Paths of code and tests are under `src/shared/packages/pyforge-marshal/`; `marshal/` stands for `src/pyforge/marshal/`, and `references/` for `.agents/skills/bmad-agent-dev/references/`.

## What the file says and how marshal reads it

**A blocked stop.** v7.3.0 leaves `status: blocked` with a `blocked_reason` (`references/finalize.md:14`, `references/factory-contract.md:24-25`). In a `-result.md` with no `## Auto Run Result`, marshal reads the two keys together as the build's own stop. It does not compare the file's `baseline_revision`: v7.3.0 keeps the first run's value when a build resumes (`references/build.md:34`), and marshal refuses to relaunch a ticket whose file reads `blocked` (`marshal/cli/dispatch.py:3761`). A `status: blocked` with no reason is no signal. The reason is read as YAML reads it, a block of indented lines too, and `null` is none. A plan's block is read by its `## Auto Run Result` and this run's baseline.

**A review's verdict.** v7.3.0 asks for a "verdict" under `## Review` (`references/finalize.md:27`) and defines no words for it. The rule is the lead's design:

1. The rule is for a file whose frontmatter has the key `review`, which v7.3.0 writes (`references/finalize.md:20`). The key may be quoted or have a blank before its colon. A file without it is read by its status and the latest entry of its `## Review Triage Log`, as at `dab3ff93`.
2. A review section is one whose level-2 heading holds, whole and in any letter case, `review`, `re-review`, `rereview` or the plural of one. It runs to the next level-2 heading written with `##`, so a level-3 heading is a line of it; a level-1 heading, and a level-2 heading written as an underlined line, do not end it. `## Review (round 2)`, `## Reviews`, `## Second review` and `## Code Review` open one; `## Reviewers`, `## Reviewer files`, `## Reviewed`, `## Preview` and an earlier build's `## Review Triage Log` do not. A code fence is left out with its lines, and one that is not closed runs to the end of the file.
3. A verdict is a line that is exactly `Verdict: PASS` or `Verdict: FAIL`, after an optional list marker (`- ` or `* `) and within optional `**`. Blanks after it are allowed.
4. The last line of the last review section that is not blank decides. `Verdict: PASS` permits, and `Verdict: FAIL` refuses under `MRS-DISP-063`. Where that line is anything else, or the section holds no line, the file is refused, save as 6 says, under `MRS-DISP-074`, and the message quotes the line. It names the section where the closing line is no verdict line at all; where the closing line is a malformed verdict line the message is rule 5's and names no section. So text below a passing line takes the pass away until the section ends with an exact line again.
5. A line in a review section whose first word is `verdict`, in any letter case, with a colon after it, and that is not one of the two exact forms, refuses the file under `MRS-DISP-074`. Blanks, list markers (`-`, `*`, `+`, `1.`, `1)`), quote marks and emphasis may stand before the word, and blanks and emphasis before the colon. It refuses in each review section, above or below an exact line, and the message quotes it (the last, where there are several).
6. A file with no review section is refused under `MRS-DISP-074` when its `review` key names a level other than `none`. A key that reads `none`, or is empty, owes no verdict: a review section that states none is no refusal there. Once a line of a review section is an exact verdict, rule 4 holds for that file too.
7. The latest entry of a `## Review Triage Log` that failed refuses the file under `MRS-DISP-063`, and no line of a review section clears it. A malformed line beside it is quoted in the same message. A status that does not land is refused under `MRS-DISP-063` too, before a missing verdict line is (T1 `:814`).

`_bmad/custom/bmad-agent-dev.toml:45` tells a build that ran a review to end its `## Review` section with the line, when to write each of the two, to write nothing below it in that section, and to begin no other line there with the word `verdict` and a colon.

**What the rule does not read.** Each of these records a failed review, and `probe_limits.py`, in the lane's scratch folder, shows the gate permitting the file. In the first five the last review section ends with `- Verdict: PASS`.

- A review section that is not the last one: a `- Verdict: FAIL` or prose in it.
- A verdict in a table cell above the closing line, and prose there.
- A level-2 heading with none of the six words, such as `## Second opinion`, after the last review section, and a level-1, level-3 or underlined `Re-review` heading under such a one.
- A `- Verdict: FAIL` in a code fence below the closing line.
- A `## Re-review` below a code fence that never closes.
- Prose in a review section of a file whose key reads `review: none`.
- A `- Verdict: FAIL` in a file with no `review` key. `tickets.py mark` writes no such key, and this file, which it began, has none.
- The second of two `review` keys, where the first reads `none`.

**What the second review added.** Its probes `p1.py` and `p2.py`, in its scratch folder, showed more forms that the list above does not hold, none of them in a tracked file:

- An inner code fence indented eight blanks closes the outer fence, so a quoted `- Verdict: PASS` inside a fence decides; a fence line indented four blanks opens a fence that hides a later `## Re-review` whose closing line is FAIL.
- A level-1 heading, or a level-2 heading written as an underlined line, after a failing verdict does not end the section, so a passing line below it decides.
- A review heading inside an HTML comment is read.
- `### Verdict: FAIL` above a closing `- Verdict: PASS` lands.
- A `review` key that is empty, `null`, `~` or `""` owes nothing, as `none` does.
- Stricter than the rule: a verdict line whose list marker is `+ ` or `1. ` is refused (the gate reads `- ` and `* `), and the heading `## The review_model key` opens a review section.
- A plan's `blocked_reason` reads differently from the base in three forms: an indented key under another key was read and is not; an unquoted sentence was not read and is; `null` was read as that word and is read as nothing.

The row `DW-marshal-142-1-3` records them. A later round on the lane branch drafted fixes for the fences, the underscore and the plan's reading. It is not part of this Story as landed: its fence rule let through two shapes that this commit refuses, and the work waits for a Story of its own.

The gate is called where a dispatch lands without a session (`marshal/cli/dispatch.py:3674`) and in the drain plan (`marshal/cli/drain_plan.py:408`). The supervisor's own landing after a build does not call it.

**The store's own files.** `corpus.py`, in the lane's scratch folder, gave the gate the 3214 tracked files of `_bmad-output/program-pyforge` that have a status, judged by their own status and as `built`. No reading differs from the gate of `dab3ff93`. Against `937dc80b` five files differ, steward's plans of Stories 101.1, 103.4, 109.2, 109.3 and 124.1: refused there for prose that begins `Verdict:`, and permitted now, since none has a `review` key. Four files have the key, the result files of steward Stories 170.4, 172.1, 172.2 and 172.3. Each reads `done` and `review: none`, holds the prose of an independent review under `## Review` and no exact line, and is permitted, as at `dab3ff93`. Story 172.2's section says `FAIL` in prose, which the gate does not read there. None of these files was edited.

**Three limits recorded as deferrals**, in the frontmatter above. `scripts/deferred_work_intake.py --fix --project marshal` minted the rows and chose their ids; the third was added after the second review.

- `DW-marshal-142-1`: marshal's verification binds to a section a v7.3.0 result file does not have.
- `DW-marshal-142-1-2`: a v7.3.0 build that stops blocked while its Story still has an earlier build's `-plan.md` completes as stopped from outside (`marshal/dispatch_supervisor/__main__.py:934`).
- `DW-marshal-142-1-3`: the forms the second review added, listed above.

## Verification & AC Proof

T1 is `tests/unit/test_dispatch_reads_the_v7_3_0_result_file.py`, T2 `tests/unit/test_dispatch_runs_one_ticket.py`, T3 `tests/unit/test_drain_plan.py`, T4 `tests/unit/test_land_gate_reads_earlier_plans_live_tree.py`. "Base" is the source of `dab3ff93` and "third pass" that of `937dc80b`, each under the tests of `449e05e3`. The runs are `redgreen.sh` in the lane's scratch folder, `python -m pytest` over the four with `-k "v7_3_0 or result_file or tickets_py or earlier_plans"`:

- base: exit 1, 271 failed, 28 passed. In 32 of the 271 the first failure is that the base's verdict has no `refusal_code`, so a row below names a base result where the assertion shows what marshal decided.
- third pass: exit 1, 132 failed, 167 passed. In 59 a file landed that must not, in 12 a file with no `review` key was refused, and in 61 the first failure is that the message did not say what stands where the verdict line belongs.
- this source: exit 0, 299 passed.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-REQ-267, a v7.3.0 file that reads `blocked` and has no commit is read as blocked | `marshal/core/dispatch_harness_done.py:377`; `marshal/dispatch_supervisor/__main__.py:881`, `:933`, `:1021`, `:3088` | T1 `:138`, the supervisor over an exited session in real git, with edits kept and with none, with the finalize switch on and off; `:178`, a push that failed; `:261`, three baselines; T2 `:357`, on the file `tickets.py mark --blocked` wrote | base: 9 failed, with `assert 'stopped_externally' == 'blocked'` or a reading of `(None, False)`; now: passed |
| MARSHL-REQ-267, a failed review under `## Review` stops the land gate | `marshal/core/dispatch_harness_done.py:549`, `:611` | T2 `:330`, a dispatch of a built ticket; T3 `:1252`, the drain plan; their `failed` cases | base: the ticket landed (`assert [] == ['MRS-DISP-063']`) and the plan would land it (`assert ['22-7-fleet'] == []`); now: `MRS-DISP-063`, no landing |
| a failed review written after a passing one does not land | `marshal/core/dispatch_harness_done.py:549`, `:574` | T1 `:486`, nine forms: `- verdict: FAIL`, `- **Verdict**: FAIL`, `- Verdict : FAIL`, an indented, a numbered and a quoted `Verdict: FAIL`, `- Failed: two defects are open`, and `- Verdict: FAIL` under `## Reviews` and `## Rereview`; T2, its `lower-case`, `prose-below-a-pass` and `reviews` cases; T3, its `prose-below-a-pass` case | third pass: all 13 failed, each with the file permitted; now: passed, `MRS-DISP-063` under the two headings and `MRS-DISP-074` for the rest |
| the line that ends the last review section decides | `marshal/core/dispatch_harness_done.py:549`, `:574` | T1 `:463`, 27 lines of prose, each below a passing line, a failing line and none; `:563`, 7 lines with a verdict inside other text; `:598`, `:656`, `:672` | third pass: the 27, the 7, `:598` and `:656` failed, on the permitted file or on the message; now: passed |
| a review that ends with the passing line lands, a failed one passed on a later round too | `marshal/core/dispatch_harness_done.py:549` | T1 `:384`, `:651`, 7 files; T2, its `passed` and `passed-again` cases; T3, its `passed` case | third pass and now: passed |
| a line that only looks like a verdict refuses | `marshal/core/dispatch_harness_done.py:453`, `:563` | T1 `:536`, 71 lines, each above and below an exact line, in an earlier section and alone; `:545`, `:623`, `:741`, `:808`; T2 and T3, their `malformed` cases | third pass: 19 of the 71 lines failed, with the file permitted, and T1 `:741` failed for the 6 headings of the next row; now: passed, `MRS-DISP-074` |
| which heading opens a review section | `marshal/core/dispatch_harness_done.py:449`, `:521` | T1 `:730`, 19 headings that do; `:696`, 9 that do not | third pass: the 6 that hold a plural or `rereview` failed `:730`; now: passed |
| a file with no `review` key reads as at the base | `marshal/core/dispatch_harness_done.py:648` | T4 `:52`, the five steward plans of the store, read from the checkout; T1 `:829`, six review sections, with a passed and a failed `## Review Triage Log` beside each; `:843`, 4 lines that are not the key | third pass: the five plans, 3 of the six and the 4 failed, refused; now: passed |
| the key alone brings such a file under the rule | `marshal/core/dispatch_harness_done.py:141`, `:648` | T4 `:60`, the same five plans with `review: medium` added; T1 `:786`, 9 forms of the key | now: passed, `MRS-DISP-074` |
| MARSHL-CAP-314, the level the `review` key names | `marshal/core/dispatch_harness_done.py:574`; `marshal/cli/dispatch.py:511`, `:527`, `:3697`; `marshal/cli/drain_plan.py:416` | T1 `:767`, `:786`, `:794`, `:814`; T2 and T3, their `prose` cases, and T2's `empty` | base: T2 and T3 landed the file; now: `MRS-DISP-074` in the finding, the journal and the plan |
| lines inside a code fence are not read | `marshal/core/dispatch_harness_done.py:521` | T1 `:750`, 5 fences, a malformed line in each too; `:760` | now: passed |
| a failed log is not cleared from a review section | `marshal/core/dispatch_harness_done.py:611` | T1 `:857`, with a level, with `none` and with no key; `:863`, `:870`, `:880` | now: passed |
| a plan's block is read by its `## Auto Run Result` | `marshal/dispatch_supervisor/__main__.py:933` | T1 `:314` | base and now: passed |
| the reason's forms, and a stop marshal could not commit | `marshal/core/dispatch_harness_done.py:141`; `marshal/dispatch_supervisor/__main__.py:1027` | T1 `:285`, `:292`, `:299`, `:197` | base: 7 of 7 forms and 4 of 5 nulls failed; now: passed |
| the tests that hold a plan's reading pass unchanged | `git diff --stat dab3ff93 --` over `test_dispatch_supervisor_blocked_halt.py`, `test_dispatch_land_only_spec_gate_89_1.py`, `test_dispatch_harness_done.py`, `test_ticket_dispatch_readers.py` and `test_dispatch_supervisor_main_loop.py`, all in `tests/unit/` | the five modules, in marshal's two suites below | the diff is empty; passed |
| a build is told what the gate reads | `_bmad/custom/bmad-agent-dev.toml:45` | `tests/unit/test_build_session_rules_render.py:129`, which renders the build session and gives the gate the two lines it is told to write, alone and with a line below them | with this source and the settings text of `937dc80b`: exit 1, 1 failed, 15 passed; now: exit 0, 16 passed |
| the store's own files | the gates of `dab3ff93`, `937dc80b` and this source, with git's blame for each file that has a review section or a `## Review Triage Log` entry and one commit for every line of the others | `corpus.py` in the lane's scratch folder | no reading differs from `dab3ff93` |
| one change at a time | 82 copies of the source with one change each, the mutant of the first review among them | `mut.py` in the lane's scratch folder, the four modules with the `-k` above | each copy failed a test; the unchanged copy: 299 passed |

The checks, on `0cf5c977`, whose source and tests are those of `449e05e3`, each read from its exit code:

- `pixi run --frozen -e pyforge-guild detectors-ci`: exit 1, on `docs-currency` alone, for nine pages. Six name a file this Story changed among their sources: `docs/how-to/detect-concurrent-agent-activity.md`, `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/judgement-vocabulary.md` and `docs/reference/story-spec-flag-block.md`. `docs/reference/roadmap.md` is generated from the ticket tree. `docs/how-to/presentation-deck.md` and `docs/explanation/the-tier-model-and-data-flow.md` name `docs/foundry/capability-id-map.yaml`, which `dab3ff93` changed. All nine are left to the lead.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, 14335 passed, 17 skipped, then 27 passed, 4 skipped.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, 742 passed.
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`: exit 0, 69 passed.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild bmad-override-check`: exit 0, 8 overrides, 37 disposition rows.

Also changed, beyond the `verify` line. A plan with `## Auto Run Result` and this run's baseline completes as `blocked` with the finalize switch on (T1 `:163`), where at `dab3ff93` it completed as stopped from outside. `blocked_reason` is read in the forms of T1 `:285` in a plan too, since the reader takes the text alone, and that reader now takes a quoted key and a blank before the colon, which T1 `:786` tests for `review` and no test holds for `blocked_reason`. `MRS-DISP-063` for a failed review tells the operator to record a passing one.

Not run: a live dispatch, which the epic's Boundaries exclude, the full `pr-preflight`, `spec_surface_check.py` and the roadmap's regeneration, which are the lead's. Not tested: the plans and result files of other worktrees under these rules. The limits listed above were probed with `probe_limits.py`; T1 `:463`, `:656`, `:696`, `:750` and `:829` hold some of them in the suite.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `adc29fdb`: FAIL. The first build read a review's verdict out of the prose under `## Review`, and the review showed it wrong both ways: a later line such as "Tests: PASS" cleared a failure, "NO-GO" read as a pass, an empty section landed, and a file with a failing `## Review Triage Log` and a later passing-looking line landed where the code before the Story refused it.

Verdict: FAIL

Second independent review, 2026-12-24, by another session, read-only, on `800a96c9`: PASS, with seven minor findings and no major one. The reading had been replaced by the lead's rule in three steps (an exact verdict line; the closing line of the last review section decides; the rule reads only a file that carries the `review` key). The review ran the first review's probes and its own against the rule and found the plain forms to hold, the first review's findings answered, no reading of 3,714 tracked files different from the base, and the five steward plans that an earlier step had refused permitted again. Its findings are forms of markdown the gate reads otherwise than markdown does, one departure of a plan's blocked reason from the base in forms no tracked file holds, and two sentences of this file, which the lead corrected (rules 2 and 4 above). The forms are listed above and recorded in a row.

The Story lands as the second review read it. A further round on the lane branch is not part of it.

Verdict: PASS
