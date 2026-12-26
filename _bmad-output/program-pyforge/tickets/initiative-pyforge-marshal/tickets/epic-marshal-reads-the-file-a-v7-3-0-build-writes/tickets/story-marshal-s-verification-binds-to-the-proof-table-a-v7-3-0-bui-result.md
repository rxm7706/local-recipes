---
title: "marshal's verification binds to the proof table a v7.3.0 build writes"
ticket: 4
status: done
---

# 142.4 result

It covers MARSHL-REQ-270 and MARSHL-CAP-314.

The paths are short: `spec_binding.py`, `gate.py`, `dispatch_prelaunch.py`, `findings.py` and `verdict.py` are in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/`; `dispatch_verify.py`, `dispatch_verification_journal.py`, `cli/dispatch.py`, `cli/drain_plan.py`, `cli/gate.py` and `adapters/harness_bmadbuild.py` in the folder above it. In `src/shared/packages/pyforge-marshal/tests/unit/` T is `test_dispatch_binds_to_the_proof_table.py`, L is `test_dispatch_binds_to_the_proof_table_live_tree.py`, R is `test_dispatch_runs_one_ticket.py`, P is `test_dispatch_prelaunch.py`, C is `test_cli.py`, G is `test_gate.py` and H is `test_harness_bmadbuild.py`. "Base" is the source of `52a64752`, and "first round" is the source of `d5be46c3`, before the fixes of the first review.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a real v7.3.0 result file that ends `built` binds | `spec_binding.py:203`, `gate.py:875`, `dispatch_verify.py:1052` | L `:53`, the supervisor's verification of the result files of steward Stories 172.2 and 173.1, set back to `built` | base: exit 1, `('refused', ...` with the message of `MRS-GATE-010`; this source: `verified`, no failed gate |
| a row with no command is refused, and the message names its first column | `spec_binding.py:221`, `gate.py:835` | T `:174`, nine cells that are empty or only a dash; T `:206`, nine tables | base: exit 1; this source: `MRS-GATE-010` with `names no command for 'REQ-2, the second'` |
| a row with no command in a first table is refused when a filled table follows it | `spec_binding.py:261` | T `:206`, the case `a-first-table`; `mutants2.py first-table-lost`, the same line without the earlier rows | this source: passed; with the fault: exit 1 |
| a file with neither section, a missing table and a table with no row are refused, each with its own message | `gate.py:835` | T `:165`, eleven files | base: exit 1; this source: `has no ... section`, `holds no proof table` or `holds a proof table with no row` |
| a heading of level 3, `</details>` and `<p>` right below a table end it | `spec_binding.py:154` | T `:113`, the cases `a-heading-below`, `a-closing-tag-below` and `a-paragraph-tag-below` | first round: exit 1, `MRS-GATE-010`; this source: no finding |
| a row marked `NOT VERIFIED` is reported and does not refuse | `gate.py:835`, `findings.py:2091`, `verdict.py:1338` | T `:226`, five rows; C `:2690` | base: exit 1; this source: one `MRS-GATE-023` of severity `warn` that names the row, `violations` 0 |
| a command of the table that the policy does not run is no finding, and marshal runs none of the table | `gate.py:835` | T `:118`, a table that names `rm -rf build`; L `:53`, the commands a fake process recorded | base: exit 1; this source: no finding; the policy's `true` ran; no command of a table did |
| an earlier plan's `## Verification` reads as before | `spec_binding.py:77` | `test_spec_binding.py`, not changed by this Story; T `:242` | base: 13 passed; this source: 13 passed |
| a plan with a `**Commands:**` list and a proof table is held to both after a build | `spec_binding.py:203`, `gate.py:875` | T `:277`, ten plans, the four of the first review among them | first round: exit 1, 4 failed, `[] == ['MRS-GATE-011']` in two; this source: `MRS-GATE-011`, and beside it `MRS-GATE-010` for a table with no row and `MRS-GATE-023` for a row not verified |
| a result file is held to its table alone | `spec_binding.py:203` | T `:282`; C `:2690`, the case `both-sections` | this source: no finding; with the file's name taken away (`mutants2.py verify-no-name`, `cligate-no-name`): exit 1 |
| before a launch a `-result.md`, and a file with the proof section and no declared command, bind to nothing | `dispatch_prelaunch.py:60`, `cli/dispatch.py:3226`, `cli/drain_plan.py:433` | R `:367`, a launch with a `-result.md` in the checkout; R `:494`, `drain --plan`; P `:100` | base: exit 1, `['MRS-DISP-050'] == []` and one refusal in the drain plan; this source: one launch, no refusal |
| before a launch a plan with both keeps its commands | `dispatch_prelaunch.py:60` | P `:106`, with a plan's name and with none | first round: exit 1, 2 failed; this source: `MRS-GATE-011` |
| `gate evaluate --story` reads the same table and prints it | `cli/gate.py:1164`, `:1451` | C `:2690`, G `:626` | base: exit 1; this source: passed |
| the journal says which sections were read and what they hold | `dispatch_verification_journal.py:159` | T `:303`; L `:53`, read back from `journal.jsonl` | base: exit 1, `spec_binding` is not among the fields; this source: the sections, the commands, the rows and the count of violations |
| the dispatch prompt gives the form the `Follow-up items` fact gives, for a result file and for a plan | `adapters/harness_bmadbuild.py:112`, `_bmad/custom/bmad-agent-dev.toml:48` | H `:281` | first round: exit 1; this source: passed |
| the page of the station verify commands says when `MRS-GATE-010` refuses a proof table | `scripts/docs_station_verify.py:61`, `docs/reference/station-verify-commands.md:18` | `scripts/docs_station_verify.py --check`; `tests/scripts/test_docs_station_verify.py` | exit 0, `current`; exit 0 |
| the row DW-marshal-142-1 is resolved with a line that cites path:line | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md:12077` | `steward preflight prove-row DW-marshal-142-1 --station marshal --per-hunk`; `scripts/deferred_work_check.py` | `prove-row ... --per-hunk`: exit 1; of the 20 hunks of this Story's two fix commits, judged as one fix, 10 are pinned, 6 inert and 4 not judged, and one hunk of Story 142.2 is unpinned (see Gates); `deferred_work_check.py`: exit 0 |
| marshal's two suites exit 0 | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | exit 0, 14418 passed, 17 skipped and 27 passed, 4 skipped, at `bf14f25d`; exit 0, 749 passed, at `cddacd8b` with the ledger's new fingerprint |

Each run is `.pixi/envs/pyforge-marshal/bin/python -m pytest <file> -q` in the worktree. The files are in `src/shared/packages/pyforge-marshal/tests/`.

Red, first round: the tests of `c074baf1` on the source of `52a64752`, by `red.sh` in the scratch folder.

| File | Exit | Last line |
| --- | --- | --- |
| `unit/test_dispatch_binds_to_the_proof_table.py` | 1 | 45 failed, 2 passed |
| `unit/test_dispatch_binds_to_the_proof_table_live_tree.py` | 1 | 2 failed |
| `unit/test_dispatch_prelaunch.py` | 1 | 6 failed, 47 passed |
| `unit/test_dispatch_runs_one_ticket.py` | 1 | 3 failed, 24 passed |
| `unit/test_gate.py` | 1 | 1 failed, 62 passed |
| `unit/test_cli.py` | 1 | 4 failed, 195 passed |
| `unit/test_findings.py` | 1 | 1 failed, 32 passed |
| `unit/test_harness_bmadbuild.py` | 1 | 1 failed, 28 passed |
| `unit/test_spec_binding.py` | 0 | 13 passed |
| `meta/test_public_contract.py` | 1 | 26 failed, 7 passed |

T was first run before the code was written: exit 1, 41 failed, 2 passed. The tests in P, R, C and G were written after the code, so their red is the run above. A later case of T, a table line with no pipe above a row with no command, was run red on an earlier form of the reader: exit 1, 1 failed, 44 passed.

Red, second round: the changed tests on the source of `d5be46c3`, before the fixes were written.

| File | Exit | Last line |
| --- | --- | --- |
| `unit/test_dispatch_binds_to_the_proof_table.py` | 1 | 8 failed, 54 passed |
| `unit/test_dispatch_binds_to_the_proof_table_live_tree.py` | 1 | 2 failed |
| `unit/test_dispatch_prelaunch.py` | 1 | 2 failed, 55 passed |
| `unit/test_gate.py` | 1 | 1 failed, 62 passed |
| `unit/test_cli.py` | 1 | 5 failed, 195 passed |
| `unit/test_harness_bmadbuild.py` | 1 | 1 failed, 28 passed |

The binding record's key is now `sections`, a list, where it was `section`. That is the red of L, of the five cases of C, of G and of one case of T. In T the other seven are the four plans with a `**Commands:**` list and a proof table and the three tables with a block right below them. In P they are the two cases of `:106`.

Green, second round, at `bf14f25d`:

| File | Exit | Last line |
| --- | --- | --- |
| `unit/test_dispatch_binds_to_the_proof_table.py` | 0 | 62 passed |
| `unit/test_dispatch_binds_to_the_proof_table_live_tree.py` | 0 | 2 passed |
| `unit/test_dispatch_prelaunch.py` | 0 | 57 passed |
| `unit/test_dispatch_runs_one_ticket.py` | 0 | 27 passed |
| `unit/test_gate.py` | 0 | 63 passed |
| `unit/test_cli.py` | 0 | 200 passed |
| `unit/test_harness_bmadbuild.py` | 0 | 29 passed |
| `unit/test_spec_binding.py` | 0 | 13 passed |

Gates, second round:

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`, at `bf14f25d` | 1, 2 failed, 747 passed: `test_skf_domain_skill.py`, four anchors of the compiled skill named the old lines of `verdict.py`; moved in `cddacd8b` |
| `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-marshal-142-1 --station marshal --per-hunk --json` | 1, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py @@ -3997,6 +3997,7 @@ of dd08665a73 is unpinned (preparatory, not a pure add)`, a commit of Story 142.2 |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2, three findings: `docs/reference/roadmap.md`, `docs/reference/github-workflows.md` and `docs/reference/station-cheat-sheet.md` are stale; a render of the last two differs in the paths of `pyforge-pip-install.yml` and in a help text of `steward` |
| `pixi run --frozen -e pyforge-guild python scripts/deferred_work_check.py`, at `bf14f25d` | 2, the row DW-marshal-142-4-1 carried the fingerprint of the intake as it was before `d5be46c3`; renewed |
| `pixi run --frozen -e pyforge-guild python scripts/deferred_work_check.py` | 0 |
| `pixi run --frozen -e pyforge-guild python scripts/deferred_work_intake.py --fix --project marshal` | 0, none ingested |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, at `bf14f25d` | 0, 14418 passed, 17 skipped and 27 passed, 4 skipped |
| `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`, at `cddacd8b` with the ledger's new fingerprint | 0, 749 passed |
| `pixi run --frozen -e pyforge-guild lint-types`, at `bf14f25d` | 0 |
| `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_docs_station_verify.py -q` | 0, 12 passed |
| `python scripts/docs_station_verify.py --check` | 0 |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q`, at `cddacd8b` | 0, 72 passed |
| `python -m pytest <file> -q` on `meta/test_skf_domain_skill.py` and `meta/test_skill_follows_the_v7_store.py`, at `cddacd8b` | 0, 10 passed; 0, 16 passed |

Other probes, from the scratch folder:

| Command | Observed |
| --- | --- |
| `mutants.py`, 21 small faults put in the source of `c074baf1` one at a time | for each, a test file this Story adds or extends exits 1 |
| `mutants2.py`, 17 small faults put in this source one at a time | for each, a test file this Story adds or extends exits 1 |
| `differential2.py 40000`, `parse_proof_table` against markdown-it-py's tables | 2395 tracked `-plan.md` and `-result.md` files, 0 differences; 40000 generated texts, 2056 differences, 5 with a row that markdown-it-py reads and this reader does not, and in each of the 5 this reader has no row, which is `MRS-GATE-010` |

How many tracked result files the new reading passes, by `.pixi/envs/pyforge-marshal/bin/python count.py` from the worktree's root, exit 0. The script:

```python
import subprocess
from pathlib import Path

from pyforge.marshal.core.dispatch_harness_done import parse_spec_status
from pyforge.marshal.core.gate import bind_story_file
from pyforge.marshal.core.spec_binding import read_story_file

names = subprocess.run(["git", "ls-files", "*-result.md"], capture_output=True, text=True, check=True).stdout.split()
passed = refused = 0
for name in names:
    text = Path(name).read_text(encoding="utf-8")
    status = parse_spec_status(text)
    if status not in ("built", "done"):
        print("not counted, status", status, name)
        continue
    record, findings = bind_story_file(*read_story_file(text, Path(name).name), ())
    if record["violations"]:
        refused += 1
        print("REFUSED", name, [f.message for f in findings])
    else:
        passed += 1
        print("passes,", len(record["proof_rows"]), "rows,", len(findings), "warnings", name)
print(len(names), "tracked;", passed, "pass,", refused, "refused")
```

Its output, with the folder `_bmad-output/program-pyforge/tickets/` cut from each path:

```text
passes, 10 rows, 0 warnings initiative-pyforge-atlas/tickets/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0/tickets/story-atlas-makes-no-deprecated-kedro-call-and-the-kedro-skills-ta-result.md
passes, 10 rows, 0 warnings initiative-pyforge-atlas/tickets/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0/tickets/story-the-dashboard-builds-and-renders-on-vizro-1-0-1-and-a-failin-result.md
passes, 6 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-spec-lint-reads-a-result-only-story-s-status-result.md
passes, 9 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-the-ledger-checks-see-a-story-whose-status-sits-in-a-result-result.md
not counted, status None initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-the-ledger-checks-see-a-story-whose-status-sits-in-a-result.md
passes, 6 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-no-reader-keeps-a-hand-typed-copy-of-a-value-the-charter-fix-result.md
passes, 5 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md
not counted, status draft initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/tickets/story-a-deck-tells-what-the-product-is-and-that-nothing-of-it-is-b-result.md
not counted, status draft initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/tickets/story-a-poster-carries-the-product-s-whole-subject-and-a-slide-dec-result.md
not counted, status draft initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/tickets/story-an-executive-summary-and-the-export-set-carry-the-product-s-result.md
not counted, status draft initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/tickets/story-the-facts-ledger-counts-the-pyforge-pipeline-workbench-unit-s-own-lines-an-result.md
not counted, status draft initiative-pyforge-herald/tickets/epic-the-pyforge-pipeline-workbench-product-gets-a-public-face/tickets/story-two-docs-pages-and-a-dossier-entry-explain-the-product-and-i-result.md
passes, 18 rows, 0 warnings initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/tickets/story-a-blocked-build-and-a-failed-review-are-read-from-the-v7-3-0-result.md
passes, 13 rows, 0 warnings initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/tickets/story-a-result-file-with-no-risk-is-reviewed-in-full-and-its-defer-result.md
not counted, status in-review initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/tickets/story-marshal-s-verification-binds-to-the-proof-table-a-v7-3-0-bui-result.md
passes, 7 rows, 0 warnings initiative-pyforge-scribe/tickets/epic-agents-md-names-the-result-file-and-says-loop-is-parked/tickets/story-agents-md-names-the-result-file-beside-the-plan-and-says-loo-result.md
REFUSED initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/tickets/story-live-bmad-surfaces-read-only-7-3-0-result.md ['the file the build wrote has no `## Verification & AC Proof` section, so it says nothing the build ran']
passes, 11 rows, 0 warnings initiative-pyforge-steward/tickets/epic-atlas-environments-lock-newest-kedro-and-vizro/tickets/story-the-atlas-member-s-floors-and-the-lock-hold-the-newest-kedro-result.md
passes, 6 rows, 0 warnings initiative-pyforge-steward/tickets/epic-atlas-environments-lock-newest-kedro-and-vizro/tickets/story-the-upstream-to-do-list-and-the-library-catalog-say-what-wou-result.md
passes, 15 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-lock-holds-bmad-method-7-3-0-build-1-and-the-module-set-result.md
passes, 20 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-skills-cli-is-given-the-module-set-s-install-ids-result.md
passes, 11 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-upstream-to-do-list-names-what-bmad-loop-must-release-result.md
passes, 10 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-a-guild-cover-may-rest-on-a-story-s-result-file-result.md
passes, 6 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-the-upstream-to-do-check-reports-a-malformed-field-as-a-find-result.md
passes, 5 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/tickets/story-the-estate-installs-conda-forge-bmad-method-7-3-0-result.md
passes, 10 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-a-devin-skills-link-starts-the-lanes-its-claude-skills-twin-result.md
passes, 19 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-skill-forge-14-is-locked-and-its-skills-are-laid-again-result.md
passes, 12 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-the-adoption-register-and-the-install-texts-say-what-the-tre-result.md
passes, 37 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-the-bmad-packages-only-selfexplainml-holds-leave-the-lock-result.md
passes, 28 rows, 0 warnings initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/tickets/story-the-tea-advisory-runs-the-skill-through-a-runner-the-operato-result.md
30 tracked; 22 pass, 1 refused
```

The file it refuses is `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/tickets/story-live-bmad-surfaces-read-only-7-3-0-result.md`. It has no `## Verification & AC Proof` section.

`docs-currency-check` pages whose `sources` name a file this Story changed: `docs/how-to/detect-concurrent-agent-activity.md`, `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/judgement-vocabulary.md`. The check does not report one of them as stale.

### Not run or not verified

- `detectors-ci`, `pr-preflight`, `spec_surface_check.py` and the coverage gate: not run.
- No v7.3.0 build was dispatched: L takes two result files of the store and sets the status back to `built`.
- Forms the reader takes otherwise than GitHub's Markdown does, by `forms.py` in the scratch folder, `probes/p3.py` of the first review and `differential2.py`:
  - Read as part of a table: a line indented four blanks below a row. Read as a table: one right below a list item, and one inside an HTML comment.
  - Not read as the section: a heading underlined with dashes, or `## Verification & AC Proof ##`.
  - Not taken as the end of the section: a level-1 or level-2 heading underlined with `=` or `-`.
  - Taken as a code fence: a fence line inside an HTML block. A table below it is not read, and the file is refused with `MRS-GATE-010`.
- A cell of the third column that holds `n/a`, `none`, `TBD`, `not run`, `skipped`, `...`, `<br>`, `&mdash;`, `&nbsp;`, `<!-- todo -->` or `\|` counts as a command. `NOT VERIFIED` in each row of a table gives warnings and no refusal, and `not verified` in lower case is not the mark.

## Follow-ups

- A dispatched ticket whose worktree holds no plan and no result file is verified with no binding. `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:1039` binds when there is a text to read, and a probe with neither file ends with the verdict `clean`, no finding and no `spec_binding`, so a build that wrote nothing passes this check. Severity: medium

## Review

Two rounds by one independent reviewer, who did not build the Story. The reports and probes are in the scratch folder `review-142-4` of this effort.

- Round 1 read the build before `d5be46c3` and ended with FAIL (code): five findings. The lead's decisions are the ten points this file's second round answers.
- Round 2 read `d5be46c3..d5b7f02f` and ended with FAIL (wording): no fault in the code or the tests, four sentences not true. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the text and closed the review.

| Finding of round 2 | Corrected at |
| --- | --- |
| A, which file `bind_story_file` refuses | `gate.py:883` |
| B, when `MRS-GATE-010` is given | `scripts/docs_station_verify.py:58`, and the page it renders |
| C, what `spec_binding_findings` reads | `dispatch_prelaunch.py:11` |
| D, which tables pass and prove nothing | `gate.py:844` |

The line of DW-marshal-142-1 reads `already fixed`, by point 3 of `.agents/memory/feedback/the-full-preflight-s-blocking-lane-preflight-prove-rows-prov.md`. The lead ran the lane and the hunk's own test after the merge:

| Command | Exit | Output |
| --- | --- | --- |
| `pyforge steward preflight prove-rows --per-hunk` at `6e0ffbfe` | 1 | one hunk unpinned: `chain.py @@ -3997,6 +3997,7 @@ of dd08665a73`, `preparatory, not a pure add`, a commit of Story 142.2 |
| `pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_bullet_deferrals.py` on a copy of doctor's source without that line | 1 | `test_a_fence_a_bullet_opens_with_ends_where_it_closes` failed; 111 passed |

- Verdict: PASS
