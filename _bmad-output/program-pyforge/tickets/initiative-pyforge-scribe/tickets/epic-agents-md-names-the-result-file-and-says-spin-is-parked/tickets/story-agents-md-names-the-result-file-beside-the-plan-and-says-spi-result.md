---
title: "`AGENTS.md` names the result file beside the plan, and says `spin` is parked"
ticket: 1
status: in-review
baseline_revision: "dab3ff93975bf8163a434dfd9dc1c9b4dbb47136"
---

## What changed

The Story covers SCRIBE-REQ-29 (`AGENTS.md` names a Story's result file beside its plan, and names `spin` as parked)
under SCRIBE-CAP-27 (`AGENTS.md` is the one place the cross-tool contract is written).

`AGENTS.md` item 2 of the Dream-first workflow says a Story's only status sits in its plan where it has one, else in its
result file. `_bmad/method/scripts/tickets.py` reads it that way: `plan_path` returns the joined file, else
`<stem>-result.md`, and `join_plans` refuses two files for one ticket. Item 3 says `spin` is parked, with its code
`MRS-SPIN-019`. `pixi run --frozen -e pyforge-guild marshal factory spin pyforge-scribe` printed that refusal and
exited 2 on 2026-12-24.

The longer forms of items 2 and 3 in `docs/reference/agents-md-on-trigger.md` say the same, and the longer form of
behavioural guideline 6 there says `spin` is parked where it lists the drivers. `CLAUDE.md`, `.cursor/rules/specs.mdc`
and `docs/reference/agent-instruction-notes.md` were changed for the same reason, and so were the tier-model page,
the backlog page and the cost-saving session page. Two comments of
`test_instruction_surface_parity.py` say the Skills CLI is given three ids for the seven harnesses. The invariants card
states neither line and is unchanged. No `bmad:context` line changed.

## Changed after the first review

The first review, on 2026-12-24, failed the Story. The first proof of this file said a search found no line that says a
plan holds a Story's only status. That search was `git grep -nIi 'only status'`, so it could find only those two words.
The review searched for a status being a plan's and found seven live lines. Commit `0fa6d0c8` is titled "Docs pages
that repeated the two reworded lines say the same"; the title overstates what it did, since it changed some of those
pages' lines and left others.

`SURF` below is `AGENTS.md CLAUDE.md GEMINI.md .cursorrules .github/copilot-instructions.md .cursor/rules .agents/rules
.agents/memory .claude/docs _bmad/custom docs/reference docs/how-to docs/explanation`. Three searches were run:

1. The review's: ``git grep -nIiE "story'?s? status|ticket'?s status|a status is" -- SURF``.
2. One that reads each list item, table row or paragraph of `SURF` and of the package READMEs whole, and prints each
   sentence that names both a plan and a status. It finds a claim that wraps over lines.
3. `git grep` for other wordings: a state or status "tracked", "recorded", "kept" or "written" in "its plan", and a
   plan that "reads" a status.

What they led to:

- The seven lines the review named now name the result file: they are on five how-to pages, on the tier-model page and
  in the record `.agents/memory/feedback/a-fix-forward-story-joins-its-done-epic.md`.
- Searches 2 and 3 found two more: the `README.md` of `pyforge-scribe` and of `pyforge-herald`. Both say so now.
- Lines beside those, on the same pages, that named the plan as what carries a status: the one-chain page's prerequisite
  and hand-edit rule, the loop page's symptoms and status step, the fresh-clone page's tracked list and proof steps, the
  tier-model page's two other sentences, one line of the estate overview, the v6 name lookup of the v7 operating card and
  three lines of the on-trigger page.
- The one-chain page also said that minting a Story writes its plan. `tickets.py add` writes an entry only; the page now
  says which command or build writes each file.
- The backlog page's status rule reads a result file, so it no longer reads a finished Story that has no plan as
  `backlog`. Steward's `story-the-estate-installs-conda-forge-bmad-method-7-3-0` is such a Story: `tickets.py status`
  reads it `done` on 2026-12-24.
- The backlog page names `marshal factory drain`, in the sentence on launching several stories and as a row of its
  table. `cli/dispatch.py` registers it with no parked guard, its cycle calls the same `dispatch_once` as
  `factory dispatch`, and `marshal factory drain --help` printed its modes.
- The team-memory record: `.agents/memory/README.md` says "Give an old record its line when you touch it; never add a
  row for a record you could correct", and its retired-names check reads *How to apply* as a live rule. So the one
  sentence was corrected, the record got its enforcement line, its row left the kept list and `KEPT_ROW_LIMIT` went from
  274 to 273.
- The guard asked only that "parked" be near the `spin` verb. It now asks that the word be said of the verb.
- The guard's status rule asked only about the words "only status". It now also fails a line that says a status is the
  plan's alone, and reads the package READMEs and the team memory for both.

No test holds the how-to pages, the explanation pages or the operating card to the status rule. The scribe live job
fires on three how-to pages and on no explanation page, and steward's trigger-map test failed a check that read them.
Holding them needs a wider trigger in `.github/workflows/pyforge-station-tests.yml`, which this Story does not change.

Lines the searches still print without a result file, and why each was left:

- Rules of `AGENTS.md` that the operator's ruling on two lines does not cover, and their longer forms: `AGENTS.md:27` and
  `AGENTS.md:66` (behavioural guideline 6), and `docs/reference/agents-md-on-trigger.md:120`, `:236` and `:242`.
  Guideline 6 still says a harness run reports by moving its plan's `status`.
- Dated text: `docs/reference/agent-instruction-notes.md:29` and `:248`, each followed by a note of 2026-12-24, and the
  dated snapshot `.claude/docs/bmad-v7-knowledge-base.md`, which says it is not revised in place.
- Passing mentions, where the plan is the thing acted on and the line does not set out to say where a status is held.
  `tickets.py find` prints the joined file under the key `plan`, a result file included. Team records
  `a-background-agent-s-stop-notice-...`, `a-memlog-decision-line-...`, `a-story-spec-that-carries-a-flag-block-...`,
  `after-dispatch-land-finalize-...`, `doctor-s-ledger-direction-check-...`, `merge-a-story-pr-...` and
  `run-post-merge-steps-...`, and the hub lines for two of them; lines of the
  execution-branch page on a `blocked` plan and a group's plans; the backlog page's `ledger-regression` section and the
  detectors page, both of which doctor Story 88.1 edits; the deferral burn-down page's audit; the generated
  `docs/how-to/pixi-tasks.md`; and the `pyforge-scribe` README's list of what graph compile reads.
- Four that are not about where a status is held: the estate overview restates the rule not to write `done` on a plan,
  the "plan" of the MCP endpoint page is the `estate-plan` duty, that of the `run-marshal-through-pixi-run` record is the
  `--plan` flag, and the card's name lookup now says "result-file", with a hyphen the search does not read.

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py`. `K` is
``pixi run --frozen -e pyforge-scribe python -m pytest T -q -k 'old_status_holder or dream_first_items or
status_and_spin or live_page'``, the command of the red runs after the review.

The first guard was run before any instruction line changed, with `-k 'old_status_holder or dream_first_items or
status_and_spin'`: exit 1, `2 failed, 8 passed, 266 deselected`, naming `AGENTS.md:8`, `AGENTS.md:9`, `CLAUDE.md:13`,
`.cursor/rules/specs.mdc:8` and lines 61, 71 and 234 of the on-trigger page.

After the review, each change to the guard was run red first, with `K`:

- Three planted lines that offer `spin` with "parked" said of something else, run with the old rule: exit 1,
  `3 failed, 12 passed, 266 deselected`. With the new rule: exit 0, `15 passed`.
- Six planted lines in the review's wordings, before the new status pattern: exit 1, `6 failed, 17 passed,
  266 deselected`. With the pattern and before any page changed: exit 1, `1 failed, 22 passed`, naming nine lines, the
  review's seven and the two READMEs. The check then read the how-to and explanation pages too, under the name
  `test_no_live_page_or_memory_record_says_a_status_is_only_its_plans`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| V1: the parity module passes | `T:3082`, `T:3090`, `T:3101`, `T:3161` | `pixi run --frozen -e pyforge-scribe python -m pytest T -q` | Exit 0, `289 passed`. |
| V2: `governance-currency` exits 0 | `AGENTS.md:8`, `AGENTS.md:9` | `pixi run --frozen -e pyforge-guild governance-currency` | Exit 0, `every skill, script and path named in 13 governed document(s) resolves`. |
| V3: `AGENTS.md` within its byte budget | `AGENTS.md:8`, `AGENTS.md:9` | `wc -c AGENTS.md; wc -l AGENTS.md`; the run of V1 | 16048 bytes of 16384, 185 lines of 199. |
| V4: the invariants card within 2,048 bytes | `.agents/rules/invariants-card.md` (unchanged) | `wc -c .agents/rules/invariants-card.md`; the run of V1 | 1541 bytes. |
| V5: no line says a plan holds a Story's only status | `AGENTS.md:8`, `.cursor/rules/specs.mdc:10`, the lines listed above | The three searches above; `T:3082`, `T:3090` | Each line the searches print that sets out which file holds a status names the result file, apart from the lines listed above. Behavioural guideline 6, among them, still names the plan alone and is not this Story's to change. |
| V6: no line offers `spin` without saying it is parked | `AGENTS.md:9`, `CLAUDE.md:14`, `docs/reference/agents-md-on-trigger.md:75` and `:237`, `docs/reference/agent-instruction-notes.md:470`, `docs/how-to/driving-a-pyforge-station-backlog.md:34` and `:40`, `docs/how-to/launch-a-cost-saving-interactive-session.md:65` | ``git grep -nIE 'factory spin\|`spin`\|dispatch`?/`?spin\|dispatch ?/ ?spin' -- SURF ':(exclude)docs/reference/roadmap.md'``; `T:3090` | No match offers `spin` as usable. Four matches do not say "parked" and offer nothing: `agent-instruction-notes.md:194` and `:327` list what the `pyforge-guild` environment holds, `.claude/docs/bmad-v7-knowledge-base.md:727` says what the verbs read, and `docs/how-to/bootstrap-a-machine-with-steward.md:160` says which checks need them. |
| V7: the two comments | `T:1881`, `T:2768` | Read against `docs/governance/bmad-module-set.toml` lines 17 to 23 | The module set names seven harnesses and the three install ids `claude-code`, `devin` and `universal`. |

The guard's `spin` rule reads `AGENTS.md`, `CLAUDE.md`, the invariants card, the per-harness files, the on-trigger page
and the notes page, outside `governance-currency:ignore` fences. The notes row at `agent-instruction-notes.md:470` is
inside a fence.

## Gates

| Command | Exit | Result |
|---|---|---|
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 | `738 passed, 5 skipped, 717 deselected` |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 | `716 passed, 1 skipped, 743 deselected` |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | `69 passed` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | Passed. |
| `pixi run --frozen -e pyforge-guild detectors-ci` | 1 | Two detectors have findings, `spec-surface` and `docs-currency`. |

`spec-surface` has one failing line: `src/shared/packages/pyforge-herald/README.md` changed and no `Surface reconcile`
line naming `pyforge-herald` moved on herald's memlog. It comes from the one sentence corrected in that file.

`docs-currency` reports `docs/reference/roadmap.md` stale against its generator, and twelve authored pages with a source
dated after their `verified:` date. Three of those were already so at `dab3ff93`:
`launch-a-cost-saving-interactive-session.md`, `presentation-deck.md` and `the-tier-model-and-data-flow.md`. The other
nine are so through this Story's changes to `AGENTS.md`, `CLAUDE.md`, the parity test and the operating card. No
`verified:` date was moved, since no page was re-verified as a whole.

Not run: the full `pr-preflight`, `spec_surface_check.py` as a stamp, `scripts/docs_roadmap.py` and the suites of
`pyforge-herald`, whose one change here is a sentence of its README.

## The operator's ruling on guideline 6, and what changed

The first ruling covered items 2 and 3 of the Dream-first workflow. The reworded item 2 says a Story's status "moves
as § Behavioural guidelines item 6 says", and guideline 6 still said a harness run reports by moving its plan's
`status`.

The operator was then asked, on 2026-12-24: "`AGENTS.md` behavioural guideline 6 says a harness run reports 'by
moving its plan's `status`'. Since 7.3.0 a new Story has a result file and no plan, and the reworded item 2 now
points at guideline 6. You ruled on items 2 and 3 only. Reword guideline 6 as well?" The answer: "Reword it too
(Recommended)". The option read: guideline 6 says the status moves in the Story's plan or result file, in the same
words item 2 now uses, and guideline 7 follows where it says "change the plan"; no other meaning changes.

What changed:

- `AGENTS.md` guideline 6: "by moving its plan's `status`" is now "by moving the Story's `status` (in its plan where
  it has one, else in its result file)".
- `AGENTS.md` guideline 7: "change the plan" is now "change the Story's plan where it has one, else its result file".
- `docs/reference/agents-md-on-trigger.md`: the longer forms of the two say the same.
- The parity test has `guideline_status_breaks`: guidelines 6 and 7 each name the result file, on `AGENTS.md` and on
  the on-trigger page. One test reads the two files and six planted cases hold the rule.
- `CLAUDE.md` names the eight guidelines and restates neither, `.cursor/rules/specs.mdc` restates item 2 and neither
  guideline, and the invariants card and its generated twin state neither guideline. None of them changed.

Where the sections above say behavioural guideline 6 still names the plan alone, they describe the files before this
ruling.

Lines that name only a plan and were left, because no ruling covers them or the ruling keeps them word for word:

- `AGENTS.md:27` (a § Policy line in the `bmad:context` block): "Never write `done` on a plan by hand; a ticket's mark
  goes through `_bmad/method/scripts/tickets.py`."
- `docs/reference/agents-md-on-trigger.md:120`, the longer form of that line: "Never write `done` on a plan by hand:
  a build ends at `built` and marshal marks `done` (operator ruling 2026-12-06 (b)); ..."
- `docs/reference/agents-md-on-trigger.md:244`, inside guideline 7's longer form: "a plan's `done`". It says what a
  harness may not write, which the ruling leaves word for word.
- `docs/reference/agents-md-on-trigger.md:249`, guideline 8's longer form: "a failed review sends the story back with
  its failures recorded in the plan."
- `.claude/docs/bmad-v7-knowledge-base.md:703`, a row of a dated snapshot that quotes the ladder of guideline 6 as it
  stood under v6.

### Red, then green

`T` is the parity test, as above. `K` is ``pixi run --frozen -e pyforge-scribe python -m pytest T -q -k
'six_and_seven or result_file_guideline_guard'``. No instruction line had changed for the two red runs.

1. The new tests in place and `guideline_status_breaks` applying only the status rules the module already had: `K`
   exit 1, `5 failed, 2 passed, 289 deselected`. Each of the five planted cases that words a guideline for a plan
   alone, or drops one, got `[]`. The check of the two files passed on the old wording.
2. With the rule that each guideline names the result file: `K` exit 1, `1 failed, 6 passed, 289 deselected`, naming
   `AGENTS.md: guideline 6 does not name the result file`, the same for guideline 7, and both again for
   `docs/reference/agents-md-on-trigger.md`.
3. After the rewording: `K` exit 0, `7 passed, 289 deselected`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|---|---|---|---|
| G1: guideline 6 says the status moves in the Story's plan or result file | `AGENTS.md:66`, `docs/reference/agents-md-on-trigger.md:236` | `K` | Exit 0, `7 passed`. |
| G2: guideline 7 follows where it said "change the plan" | `AGENTS.md:67`, `docs/reference/agents-md-on-trigger.md:243` | `K` | Exit 0, `7 passed`. |
| G3: no other words of either guideline changed | `AGENTS.md:66`, `AGENTS.md:67` | A script that put the old phrases back into each file and compared it with the file at the branch head before this change | `AGENTS.md` equalled it byte for byte; the on-trigger page equalled it word for word (two items were rewrapped). |
| G4: either guideline worded for a plan alone fails | `T:3169`, `T:3172`, `T:3185`, `T:3231` | The red runs above | Red as listed, green after. |
| G5: the parity module passes | `T` | `pixi run --frozen -e pyforge-scribe python -m pytest T -q` | Exit 0, `296 passed`. |
| G6: `AGENTS.md` within its byte and line budgets | `AGENTS.md:66`, `AGENTS.md:67` | `wc -c AGENTS.md; wc -l AGENTS.md` | 16152 bytes of 16384, 185 lines of 199. |
| G7: the invariants card states neither guideline and is within 2,048 bytes | `.agents/rules/invariants-card.md` (unchanged) | `grep -nE "State over action\|Harness-owned"` on the card and its twin; `wc -c` | No match; 1541 bytes, the twin 1540. |

| Command | Exit | Result |
|---|---|---|
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` | 0 | `738 passed, 5 skipped, 724 deselected` |
| `pixi run --frozen -e pyforge-scribe pyforge-scribe-live-test` | 0 | `723 passed, 1 skipped, 743 deselected` |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0 | `69 passed` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | Passed. |
| `pixi run --frozen -e pyforge-guild governance-currency` | 0 | `every skill, script and path named in 13 governed document(s) resolves` |

The lane brief gave `python -m pyforge.doctor.sources governance-currency` for the last check. That exits 2, since
`governance-currency` is not one of that command's sources; the pixi task of the same name was run instead.

Not run after this change: `detectors-ci`, the full `pr-preflight` and a spec-surface stamp. The on-trigger page's
`verified:` date was not moved, since the page was not re-verified as a whole.

## Review

First independent review, 2026-12-24, by a session that had not built the Story, read-only, on `793f994b`: FAIL, on one major finding and three minor ones. The section "Changed after the first review" above says what they were and what was changed.

Verdict: FAIL

Second independent review, 2026-12-24, by another session that had built none of it, read-only, on `7a8b5e73`: PASS, with minor findings.

- `AGENTS.md` changes only in items 2 and 3 of the Dream-first workflow and in behavioural guidelines 6 and 7; its `bmad:context` block is identical to the base's; it is 16,152 bytes. The reviewer ran the parity module (296 passed), the currency and index tests (112 and 19 passed) and steward's trigger-map test (69 passed), and saw the guards of the head fail on the base's text.
- Of the first review's findings, 1, 2 and 4 are answered and 3 in part.
- Minor 1: the guards still accept some false sentences. The reviewer's probe returned no finding for "A Story's plan holds its status.", for "moving its plan's `status`." and for "`marshal factory spin` is parked no longer." So line 65 of this file and the comment at line 3004 of the test say the guards catch more than they do.
- Minor 2: `src/shared/packages/pyforge-marshal/README.md:44` lists `factory spin` without saying it is parked.
- Minor 3: `docs/reference/agents-md-on-trigger.md:433-434` still calls only the plan the source of record, and this file does not list it among what was left.
- Minor 4: line 76 of this file, "Guideline 6 still says", is no longer so on the head, since the section on the operator's ruling changed it; the counts at lines 112 and 114 are those of an earlier head.
- Two smaller points: the team-memory record's line 12 still says a build writes its plan, and line 55 of the execution-branch how-to says more than the Policy line it rests on.
- `detectors-ci` was not run after `d9f55b8e`; before it, it failed on `docs-currency` and on one `spec-surface` line for herald's README.

None of the second review's findings is fixed by this Story's commits.

Verdict: PASS
