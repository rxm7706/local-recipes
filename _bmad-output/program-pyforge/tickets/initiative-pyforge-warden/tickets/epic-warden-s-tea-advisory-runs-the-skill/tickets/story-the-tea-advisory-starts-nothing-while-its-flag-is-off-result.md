---
title: "the TEA advisory starts nothing while its flag is off"
ticket: 2
status: done
---

# 40.2 result

WARDEN-REQ-52, WARDEN-CAP-23.

In the tables, `K/` is `src/shared/packages/pyforge-warden/src/pyforge/warden/`, TEA is `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`, and SELF is `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`. Line numbers are those of `811ac79b`, the lane's code commit; the how-to's are those of `6612db26`. The scratch folder is `warden-40-2`.

## Verification & AC Proof

"Red" is the two test files of `811ac79b` on the sources of `e20450c3`, the commit the lane starts from: `git archive e20450c3 src/shared/packages/pyforge-warden` unpacked in the scratch folder, TEA and SELF copied onto it, its `src` first on `PYTHONPATH`, then `python -m pytest <TEA> <SELF> -q -p no:cacheprovider` in the environment `pyforge-warden`. It printed `12 failed, 121 passed`, exit 1. "Green" is `python -m pytest <file> -q` on the lane, one file at a time: TEA printed `103 passed`, exit 0; SELF printed `30 passed`, exit 0.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| Flag off, scanner enabled, stand-in runner named: the runner does not start | `K/tea_advisory.py:423`, `:450`; `K/engines.py:638` | TEA, `test_with_the_flag_off_a_named_runner_does_not_start_and_the_report_says_why`, on a project with nothing to assess and on one that exits 1 | red: `assert not True`, `where True = exists()`, on the marker the stand-in writes when it starts; green: passed |
| The same scan starts no command that the scan without the scanner does not start | `K/tea_advisory.py:450` | the same test, which records the first word of each `subprocess.run` call of both scans | green: passed; the red run stopped at the marker, before this assertion |
| The report holds one skip record, and it names the flag | `K/engines.py:648`; `K/tea_advisory.py:450` | the same test, and `test_with_the_flag_off_and_no_runner_named_the_one_record_names_the_flag` | red for the second: the reason was `no runner is named: set WARDEN_TEA_REVIEW_RUNNER to a command that runs the skill bmad-tea-test-review`; green: passed |
| Status, exit code and the report's other keys are those of the scan without the scanner | `K/tea_advisory.py:424` | the same tests, through `_assert_only_the_advisory_differs`, and `test_with_the_flag_off_a_project_without_the_roster_entry_is_not_refused` | red for the last: the report held no advisory record, `assert None is not None`; green: passed |
| A flag tree that is missing, is not JSON, lacks the key or has the flag disabled starts no runner | `K/engines.py:644` | TEA, `test_a_flag_tree_that_does_not_say_on_starts_no_runner`, four cases | red: the marker exists in each; green: passed |
| Flag on: the runner starts, and Story 40.1's tests pass | the fixture at TEA line 52, which gives each test a tree with the flag on | TEA, the whole file | green: `103 passed`, of which 95 are Story 40.1's |
| `--self-check` reports the flag of an enabled scanner and starts no runner | `K/engines.py:1077` to `:1093` | SELF, `test_self_check_reports_the_flag_of_an_enabled_tea_advisory` (on and off), `test_self_check_counts_a_flag_it_cannot_read_as_off`, `test_self_check_names_which_half_of_the_tea_advisory_is_missing` | red: the flag's key was not in the line `[self-check] tea ok -- tea-test-review: [modules.tea] roster entry present and a runner named ...`; green: passed |
| `--self-check` reads no flag for a scanner that is not enabled | `K/engines.py:1078` | SELF, `test_self_check_reads_no_flag_for_a_scanner_that_is_not_enabled` | passed on both sources; it fails with the change named in the next table |
| The key is in the tree and the overlays, off in the three environments, with the five metadata fields its neighbours have | `src/platform/config/flags.json:633`; `src/platform/config/flag-overlays.json:45`, `:158`, `:271` | `src/shared/packages/pyforge-core/tests/unit/test_flags.py`; `src/platform/tests/test_openfeature_file_flags.py` | `5 passed`, exit 0; `54 passed`, exit 0 |
| `flag-gate-check` with the block in both Story files | the `flag:` blocks of Stories 40.1 and 40.2 | `python scripts/flag_gate_check.py` | first run exit 1, under "Gates"; then exit 0, `2398 story spec(s) judged (rule date 2026-09-28): 0 fail, 0 warn` |
| The how-to names the flag, and its commands turn it on | `docs/how-to/scan-for-compliance-with-warden.md:117` to `:151` | `probe.sh` in the scratch folder, with a stand-in runner | the table "The how-to's commands" below |
| The runners the tests name are stand-ins | TEA, SELF | `grep -rnE "setenv\((_RUNNER_SETTING\|\"WARDEN_TEA_REVIEW_RUNNER\")" src/shared/packages/pyforge-warden/tests` | 29 lines. The words they set: scripts and planted files the tests write, `/opt/stand-in/runner`, `my-runner`, blank values, `/opt/runner 'unclosed`, and a path in the test's folder that does not exist |

### Each part reverted alone

`mutants.py` in the scratch folder copies the package, changes one place, and runs TEA and SELF on the copy.

| Change to the copy | Exit | Result |
| --- | --- | --- |
| none | 0 | `133 passed` |
| the plugin does not read the flag | 1 | `8 failed, 125 passed` |
| no record while the flag is off | 1 | `8 failed, 125 passed` |
| `--self-check` reads the flag of a scanner that is not enabled | 1 | `5 failed, 128 passed` |
| the default given to `read_boolean` is `True` | 1 | `3 failed, 130 passed` |
| `--self-check` does not read the flag | 1 | `2 failed, 131 passed` |
| the roster is read while the flag is off | 1 | `1 failed, 132 passed` |
| a flag tree that `read_boolean` refuses raises | 1 | `1 failed, 132 passed` |

### The how-to's commands

`probe.sh` ran `python -m pyforge.warden.cli scan` on a project that holds a `[modules.tea]` table and no manifest. Its stand-in runner writes a file when it starts, and a verdict with the score 40.

| Case | Exit | Advisory | Stand-in started |
| --- | --- | --- | --- |
| the repository's own tree, scanner enabled, runner named | 0 | one skip record that names the flag | no |
| the how-to's three commands, then the same scan with `PYFORGE_FLAGS_PATH` | 0 | score 40, `Request Changes` | yes |
| no `PYFORGE_FLAGS_PATH`, started inside a project whose own tree has the flag on | 0 | score 40, `Request Changes` | yes |
| the same project, started from the repository root | 0 | one skip record that names the flag | no |
| the flag on in all three environments of the copy | 2 | no report; `FlagClockMismatchError` on standard error | no |

`diff` of the overlays and their copy shows one changed line. Of the tree's 111 keys, `pyforge.warden.tea_test_review` alone reads another value from the copy of both files. From a copy of `flags.json` alone nine other warden keys do, `pyforge.warden.non_python_ecosystems` among them.

### Gates

| Command | Exit code and result |
| --- | --- |
| `python scripts/flag_gate_check.py`, first run after the `flag:` blocks | 1: `flag-test-file-missing` for Story 40.1, whose result file named test files by abbreviated paths; `83526bda` writes those paths in full |
| doctor's source `docs-currency` | 2: `docs/reference/roadmap.md`, `docs/reference/station-cheat-sheet.md`, `docs/how-to/cut-over-to-bmad-v7.md`, `docs/explanation/platform-deployment-architecture.md`, `docs/explanation/herald-four-moments.md`. This Story made `docs/explanation/platform-deployment-architecture.md` stale: it lists `src/platform/config/flag-overlays.json` as a source |
| doctor's source `home-path-citations` | 2: line 89 of the result file of doctor Story 89.2, which the lane started from. An earlier run also named two lines of the how-to; `c642d6f3` changes them |
| `python scripts/bmad_tea_playwright.py --project pyforge-warden --check`, before `85cf7995` | 1: `missing story id(s) in matrix: 40.2` |
| doctor's sources `ticket-trace`, `deferred-work`, `spec-lint` | 0, each |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 |
| `tests/scripts/test_flag_gate_check.py` | 0: `222 passed` |
| `tests/scripts/test_flag_inventory.py` | 0: `97 passed` |
| `tests/scripts/test_flag_rule.py` | 0: `231 passed, 1 skipped` |
| `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` | 0: `72 passed` |
| `src/shared/packages/pyforge-doctor/tests/unit/test_flag_kill_switch.py` | 0: `10 passed` |
| `src/shared/packages/pyforge-doctor/tests/unit/test_live_flag_kill_switch.py` | 0: `2 passed` |

Warden's other test files, each run alone, each exit 0:

- `src/shared/packages/pyforge-warden/tests/unit/test_report.py`: `48 passed`
- `src/shared/packages/pyforge-warden/tests/unit/test_scanner_plugins.py`: `13 passed`
- `src/shared/packages/pyforge-warden/tests/unit/test_hooks.py`: `14 passed`
- `src/shared/packages/pyforge-warden/tests/unit/test_default_warden_without_checkmarx.py`: `4 passed`
- `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py`: `29 passed, 4 skipped`
- `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py`: `44 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py`: `51 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py`: `7 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_live_tree_marker.py`: `25 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_pr_gate_plugin_registration.py`: `7 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_subprocess_sole_site.py`: `46 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_verdict_sole_ownership.py`: `133 passed`
- `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py`: `16 passed`

### Not run or not verified

- Warden's two suites, `pyforge-warden-test` and `pyforge-warden-live-test`. Whole suites are held for this lane. The lead ran both on the merged branch at `348c5322` on 2026-12-24, and the full gate ran them at `2d7714bc`: exit 0 each time.
- The whole suites of core, the platform, doctor and steward.
- `detectors-ci`, `pr-preflight` and `spec_surface_check.py`.
- A real runner. No agent session was started.
- A scan with the flag off that the station's MCP face or a fleet scan starts.
- The how-to's `sed` command with a `sed` other than GNU's.

## Follow-ups

- A scanned project can turn the TEA advisory's flag on for itself. `resolve_flags_path` at src/shared/packages/pyforge-core/src/pyforge/core/cutover_root.py:43 reads the first flag tree it finds from the folder a command starts in, upwards, when `PYFORGE_FLAGS_PATH` is not set and also, without a message, when it names no file. A scan started inside a project that holds its own `src/platform/config/flags.json` reads that tree, so the project decides `pyforge.warden.tea_test_review`; a stand-in runner started that way in the build and in the review of warden Story 40.2. The scanner and the runner still have to be set by the operator, and the how-to says all of this. Severity: medium

## Review

One round by an independent reviewer, who did not build the Story, on `e20450c3..6612db26` and the merge `92189322`. The report is in the scratch folder `review-40-2` of this effort. It ended with FAIL (wording): no fault in the code, four texts not true in one case each, and one new message no test held. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the texts and closed the review.

| Finding | What the lead did |
| --- | --- |
| 1, the line numbers of the how-to | the sentence above the table names both commits |
| 2, a `PYFORGE_FLAGS_PATH` that names no file | the reviewer's texts in the how-to, and the item under `## Follow-ups` |
| 3, `--self-check` and the flag | the reviewer's texts in the how-to and the companion; `engines.py:1086` says "tries to start" |
| 4, the scan with no `[modules.tea]` table | one sentence in the compiled skill |
| 5, the message of an enabled scanner with the flag on | one more assertion in `test_self_check_reports_the_flag_of_an_enabled_tea_advisory` |

- Verdict: PASS
