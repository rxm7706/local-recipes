---
title: "marshal's verification binds to the proof table a v7.3.0 build writes"
ticket: 4
status: in-review
---

# 142.4 result

The paths are short: `spec_binding.py`, `gate.py`, `dispatch_prelaunch.py`, `findings.py` and `verdict.py` are in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/`; `dispatch_verify.py`, `dispatch_verification_journal.py`, `cli/dispatch.py`, `cli/drain_plan.py`, `cli/gate.py` and `adapters/harness_bmadbuild.py` in the folder above it. In `src/shared/packages/pyforge-marshal/tests/unit/` T is `test_dispatch_binds_to_the_proof_table.py`, L is `test_dispatch_binds_to_the_proof_table_live_tree.py`, R is `test_dispatch_runs_one_ticket.py`, P is `test_dispatch_prelaunch.py`, C is `test_cli.py`, G is `test_gate.py` and H is `test_harness_bmadbuild.py`. "Base" is the source of `52a64752` with this Story's tests.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| a real v7.3.0 result file that ends `built` binds | `spec_binding.py:191`, `gate.py:870`, `dispatch_verify.py:1052` | L `:53`, the supervisor's verification of the result files of steward Stories 172.2 and 173.1, set back to `built` | base: exit 1, `('refused', ...` with the message of `MRS-GATE-010`; this source: `verified`, no failed gate |
| a row with no command is refused, and the message names its first column | `spec_binding.py:203`, `gate.py:834` | T `:166`, nine cells that are empty or only a dash; T `:194`, seven tables | base: exit 1; this source: `MRS-GATE-010` with `names no command for 'REQ-2, the second'` |
| a file with neither section, a missing table and a table with no row are refused, each with its own message | `gate.py:834` | T `:157`, eleven files | base: exit 1; this source: `has no ... section`, `holds no proof table` or `holds a proof table with no row` |
| a row marked `NOT VERIFIED` is reported and does not refuse | `gate.py:834`, `findings.py:2091`, `verdict.py:1337` | T `:214`, five rows; C `:2689` | base: exit 1; this source: one `MRS-GATE-023` of severity `warn` that names the row, `violations` 0 |
| a command the policy does not run is no finding, and marshal runs none of the table | `gate.py:834` | T `:110`, a table that names `rm -rf build`; L `:53`, the commands a fake process recorded | base: exit 1; this source: no finding; the policy's `true` ran; no command of a table did |
| an earlier plan's `## Verification` reads as before | `spec_binding.py:76` | `test_spec_binding.py`, not changed by this Story; T `:230` | base: 13 passed; this source: 13 passed |
| a plan a v7.3.0 build put its proof in reads as a result file | `spec_binding.py:191` | T `:238` | base: exit 1, `MRS-GATE-011`; this source: no finding with a filled table, `MRS-GATE-010` with an empty one |
| before a launch a result file binds to nothing | `dispatch_prelaunch.py:60`, `cli/dispatch.py:3226`, `cli/drain_plan.py:433` | R `:367`, a launch with a `-result.md` in the checkout; R `:494`, `drain --plan`; P `:98` | base: exit 1, `['MRS-DISP-050'] == []` and one refusal in the drain plan; this source: one launch, no refusal |
| `gate evaluate --story` reads the same table and prints it | `cli/gate.py:1161`, `:1452` | C `:2689`, G `:626` | base: exit 1; this source: passed |
| the journal says which section was read and what the table recorded | `dispatch_verification_journal.py:159` | T `:263`; L `:53`, read back from `journal.jsonl` | base: exit 1, `spec_binding` is not among the fields; this source: the section, the rows and the count of violations |
| the dispatch prompt says how each file records a problem left | `adapters/harness_bmadbuild.py:112` | H `:283` | base: exit 1; this source: passed |
| the row DW-marshal-142-1 is resolved with a line that cites path:line | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md:12077` | `steward preflight prove-row DW-marshal-142-1 --station marshal --per-hunk`; `scripts/deferred_work_check.py` | `prove-row ... --per-hunk`: exit 1; of the 20 hunks of this Story's first commit 10 are pinned, 6 inert and 4 not judged, and one hunk of Story 142.2 is unpinned (see Gates); `deferred_work_check.py`: exit 0 |
| marshal's two suites exit 0 | | `pyforge-marshal-test`, `pyforge-marshal-live-test` | NOT VERIFIED: not run in this lane |

Red runs, by `red.sh` in the scratch folder: it takes this Story's change out of the source, runs `.pixi/envs/pyforge-marshal/bin/python -m pytest <file> -q` for each file, and puts the change back. The files are in `src/shared/packages/pyforge-marshal/tests/`.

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

Green runs, by `final.sh` in the scratch folder, the same command in the worktree:

| File | Exit | Last line |
| --- | --- | --- |
| `unit/test_dispatch_binds_to_the_proof_table.py` | 0 | 47 passed |
| `unit/test_dispatch_binds_to_the_proof_table_live_tree.py` | 0 | 2 passed |
| `unit/test_dispatch_prelaunch.py` | 0 | 53 passed |
| `unit/test_dispatch_runs_one_ticket.py` | 0 | 27 passed |
| `unit/test_gate.py` | 0 | 63 passed |
| `unit/test_cli.py` | 0 | 199 passed |
| `unit/test_findings.py` | 0 | 33 passed |
| `unit/test_harness_bmadbuild.py` | 0 | 29 passed |
| `unit/test_spec_binding.py` | 0 | 13 passed |
| `unit/test_drain_reads_the_ticket_tree.py` | 0 | 19 passed |
| `unit/test_drain_plan.py` | 0 | 93 passed |
| `unit/test_needs_holds_a_ticket.py` | 0 | 18 passed |
| `unit/test_ticket_dispatch_readers.py` | 0 | 44 passed |
| `unit/test_dispatch_verification.py` | 0 | 35 passed |
| `unit/test_dispatch_verification_live_tree.py` | 0 | 56 passed |
| `unit/test_dispatch_verify_merge_tree.py` | 0 | 6 passed |
| `unit/test_dispatch_reverify.py` | 0 | 90 passed |
| `unit/test_dispatch.py` | 0 | 159 passed |
| `unit/test_dispatch_supervisor_main_loop.py` | 0 | 165 passed |
| `unit/test_dispatch_supervisor_verify_fix.py` | 0 | 65 passed |
| `unit/test_dispatch_cap4_verification_reporting.py` | 0 | 9 passed |
| `unit/test_verdict.py` | 0 | 74 passed |
| `meta/test_public_contract.py` | 0 | 33 passed |
| `meta/test_ad3_ad4_import_linter.py` | 0 | 9 passed |
| `meta/test_ad7_verdict_sole_ownership.py` | 0 | 644 passed |
| `meta/test_ad23_inline_key_format_guard.py` | 0 | 224 passed |
| `meta/test_ad34_egress_registry_completeness.py` | 0 | 273 passed |
| `meta/test_finding_remedy_reference_sync.py` | 0 | 3 passed |
| `meta/test_skill_follows_the_v7_store.py` | 0 | 16 passed |
| `meta/test_skf_domain_skill.py` | 0 | 10 passed |
| `meta/test_spec_names_live_paths.py` | 0 | 7 passed |
| `meta/test_tree_read_guard.py` | 0 | 17 passed |
| `meta/test_ticket_status_literals_stay_in_the_table.py` | 0 | 5 passed |

Gates:

| Command | Exit |
| --- | --- |
| `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-marshal-142-1 --station marshal --per-hunk --json` | 1, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py @@ -3997,6 +3997,7 @@ of dd08665a73 is unpinned (preparatory, not a pure add)`, a commit of Story 142.2 |
| `pixi run --frozen -e pyforge-guild docs-currency-check` | 2, one finding: `docs/reference/roadmap.md` is stale |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | 0, 69 passed |
| `pixi run --frozen -e pyforge-guild python scripts/deferred_work_check.py` | 0 |
| `pixi run --frozen -e pyforge-guild python scripts/deferred_work_intake.py --fix --project marshal` | 0, 1 ingested, now DW-marshal-142-4-1; a second run 0, none ingested |

Other probes, from the scratch folder:

| Command | Observed |
| --- | --- |
| `mutants.py`, 21 small faults put in the source one at a time | for each, a test file this Story adds or extends exits 1 |
| `differential.py 40000`, `parse_proof_table` against markdown-it-py's tables | 2382 tracked `-plan.md` and `-result.md` files, 0 differences; 40000 generated texts, 1895 differences, 0 with a row that markdown-it-py reads and this reader does not |

How many tracked result files the new reading passes, by `.pixi/envs/pyforge-marshal/bin/python count.py` from the worktree's root, exit 0, before this file was tracked. The script:

```python
import subprocess
from pathlib import Path

from pyforge.marshal.core.dispatch_harness_done import parse_spec_status
from pyforge.marshal.core.gate import bind_story_file
from pyforge.marshal.core.spec_binding import parse_success_signal, read_proof

names = subprocess.run(["git", "ls-files", "*-result.md"], capture_output=True, text=True, check=True).stdout.split()
passed = refused = 0
for name in names:
    text = Path(name).read_text(encoding="utf-8")
    status = parse_spec_status(text)
    if status not in ("built", "done"):
        print("not counted, status", status, name)
        continue
    record, findings = bind_story_file(parse_success_signal(text), read_proof(text, Path(name).name), ())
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
passes, 6 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-spec-lint-reads-a-result-only-story-s-status-result.md
passes, 9 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-the-ledger-checks-see-a-story-whose-status-sits-in-a-result-result.md
not counted, status None initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/tickets/story-the-ledger-checks-see-a-story-whose-status-sits-in-a-result.md
passes, 6 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-no-reader-keeps-a-hand-typed-copy-of-a-value-the-charter-fix-result.md
passes, 5 rows, 0 warnings initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/tickets/story-the-chain-standard-draws-the-v7-tree-result.md
passes, 18 rows, 0 warnings initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/tickets/story-a-blocked-build-and-a-failed-review-are-read-from-the-v7-3-0-result.md
not counted, status in-review initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/tickets/story-a-result-file-with-no-risk-is-reviewed-in-full-and-its-defer-result.md
passes, 7 rows, 0 warnings initiative-pyforge-scribe/tickets/epic-agents-md-names-the-result-file-and-says-spin-is-parked/tickets/story-agents-md-names-the-result-file-beside-the-plan-and-says-spi-result.md
REFUSED initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/tickets/story-live-bmad-surfaces-read-only-7-3-0-result.md ['the file the build wrote has no `## Verification & AC Proof` section, so it says nothing the build ran']
passes, 15 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-lock-holds-bmad-method-7-3-0-build-1-and-the-module-set-result.md
passes, 20 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-skills-cli-is-given-the-module-set-s-install-ids-result.md
passes, 11 rows, 0 warnings initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/tickets/story-the-upstream-to-do-list-names-what-bmad-loop-must-release-result.md
passes, 6 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-the-upstream-to-do-check-reports-a-malformed-field-as-a-find-result.md
passes, 5 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/tickets/story-the-estate-installs-conda-forge-bmad-method-7-3-0-result.md
passes, 19 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-skill-forge-14-is-locked-and-its-skills-are-laid-again-result.md
passes, 37 rows, 0 warnings initiative-pyforge-steward/tickets/epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/story-the-bmad-packages-only-selfexplainml-holds-leave-the-lock-result.md
passes, 28 rows, 0 warnings initiative-pyforge-warden/tickets/epic-warden-s-tea-advisory-runs-the-skill/tickets/story-the-tea-advisory-runs-the-skill-through-a-runner-the-operato-result.md
17 tracked; 14 pass, 1 refused
```

The file it refuses is `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/tickets/story-live-bmad-surfaces-read-only-7-3-0-result.md`. It has no `## Verification & AC Proof` section.

`docs-currency-check` pages whose `sources` name a file this Story changed: `docs/how-to/detect-concurrent-agent-activity.md`, `docs/how-to/manage-worktrees-with-bmad.md`, `docs/how-to/troubleshoot-bmad-agent-loops.md`, `docs/how-to/work-from-a-fresh-clone.md`, `docs/reference/judgement-vocabulary.md`. The check does not report one of them as stale.

### Not run or not verified

- `pyforge-marshal-test`, `pyforge-marshal-live-test` and the coverage gate: not run.
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`: not run.
- No v7.3.0 build was dispatched: L takes two result files of the store and sets the status back to `built`.
- Forms the reader takes otherwise than GitHub's Markdown does:
  - Read as part of a table: a line indented four blanks below a row. Read as a table: one right below a list item, and one inside an HTML comment.
  - Not read as the section: a heading underlined with dashes, or `## Verification & AC Proof ##`.
- `n/a` or `none` in the third column counts as a command, and `not verified` in lower case is not the mark.
- `docs/reference/station-verify-commands.md` describes `MRS-GATE-010` for a spec with a `## Verification` section and says nothing of a result file. It was not changed.

## Follow-ups

- A dispatched ticket whose worktree holds no plan and no result file is verified with no binding. `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:1039` binds when there is a text to read, and a probe with neither file ends with the verdict `clean`, no finding and no `spec_binding`, so a build that wrote nothing passes this check. Severity: medium

## Review
