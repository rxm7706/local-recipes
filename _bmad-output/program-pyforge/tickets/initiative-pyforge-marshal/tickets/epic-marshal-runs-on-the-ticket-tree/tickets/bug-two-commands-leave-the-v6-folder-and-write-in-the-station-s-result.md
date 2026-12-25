---
title: "two commands leave the v6 folder and write in the station's initiative"
ticket: 31
status: done
---

## Verification & AC Proof

`P` is `src/shared/packages/pyforge-marshal`, `A` is `P/src/pyforge/marshal/cli/adapters.py`, `TA` is `P/tests/unit/test_adapters_cli.py`, `TM` is `P/tests/unit/test_model_list_refresh.py`. `RUN` is `<repository root>/.pixi/envs/pyforge-marshal/bin/python -m pytest <files> -q -n 2 --no-header`, run from `P`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| MARSHL-CAP-6: `adapters matrix` writes `conformance/matrix/<hostname>.md` in the initiative folder, and no `projects/<slug>/planning-artifacts` exists after it | `A:2313`, `A:2327` | `RUN` with `TA::test_matrix_is_written_in_the_stations_initiative_folder` | exit 0 |
| MARSHL-CAP-6: the same, by the command on this tree | `A:2327` | `.pixi/envs/pyforge-marshal/bin/marshal adapters matrix pyforge-marshal --json`, then `ls -d _bmad-output/projects/*/planning-artifacts` | exit 0, no finding, `data.path` ends in `initiative-pyforge-marshal/conformance/matrix/FRAMEWORK-2024.md`; `ls` finds no such folder. The file was removed after the run. |
| MARSHL-CAP-6: `adapters models --write` writes `model-lists/` in the initiative folder, a later day's run compares with it, and no `projects/<slug>/planning-artifacts` exists after either | `A:2608`, `A:2641` | `RUN` with `TM::test_models_cli_writes_in_the_initiative_folder_and_a_later_day_compares_with_it` | exit 0 |
| MARSHL-CAP-6: `adapters matrix` of a slug that is neither a station's nor `guild` writes no file and ends in a finding | `A:2313` | `RUN` with `TA::test_matrix_of_a_slug_that_names_no_station_writes_nothing_and_says_so` | exit 0 |
| MARSHL-CAP-6: the same, by the command on this tree | `A:2313` | `.pixi/envs/pyforge-marshal/bin/marshal adapters matrix acme --json` | exit 4, one finding, `MRS-MATRIX-002`, `'acme' names no initiative`; no `path` in `data`, six rows |
| MARSHL-CAP-6: `adapters models` of such a slug writes no file; with `--write` it ends in a finding | `A:2608`, `A:2614` | `RUN` with `TM::test_models_cli_of_a_slug_that_names_no_station_writes_no_snapshot`, `write` true and false | exit 0; `MRS-MDL-004` with `--write`, no finding without it |
| MARSHL-CAP-6: marshal:AD-37 names the new place | the architecture page, `:405` | a read of that line; no check reads it | the line names `conformance/matrix/<hostname>.md` in the station's initiative folder |

### Red, before the code change

- `RUN` with `tests/unit/test_adapters_cli.py tests/unit/test_model_list_refresh.py tests/unit/test_model_list_cli_transport.py tests/unit/test_findings.py`: exit 1, `19 failed, 179 passed`. The tests the table names are among the 19, both cases of the last one included, and so is `tests/unit/test_findings.py::test_registered_codes_contains_the_real_codes`.
- `scripts/v6_planning_path_check.py` after the code change and before the baseline edit: exit 1, one stale entry.

### Green

- `RUN` with those four files, `tests/unit/test_verdict.py`, `tests/unit/test_retrofit_flags.py`, `tests/meta/test_public_contract.py`, `tests/meta/test_skf_domain_skill.py` and `tests/meta/test_skill_follows_the_v7_store.py`: exit 0, `433 passed`.
- `tests/scripts/test_v6_planning_path_check.py` in `pyforge-guild`: exit 0, `80 passed`.
- `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` in `pyforge-steward`: exit 0, `72 passed`.
- `ruff check` and `ruff format --check` on `P`: exit 0 each.

### The proof of DW-marshal-139-31-1

- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-marshal-139-31-1 --station pyforge-marshal --per-hunk`, with `origin/main` at `eaf1d0904651`: exit 0; `without-fix` fails, `with-fix` passes, two hunks inert (comments).
- The same tool from a scratch script that puts `e68b3f6c` in the place of `origin/main`: exit 0; five hunks pinned, the same two inert.
- DW-steward-165-9-7 is resolved as a duplicate of that row. While it carried the `fixed:` line itself, `prove-row DW-steward-165-9-7 --station pyforge-steward --per-hunk` exited 2, `the test file 'src/shared/packages/pyforge-marshal/tests/unit/test_adapters_cli.py' is not one of pyforge-steward's tracked test files`.

### Gates

`TMPDIR` was on disk, and each suite ran with `PYTEST_XDIST_AUTO_NUM_WORKERS=5`, the two at the same time.

- `ticket-trace`, before this file named `MARSHL-CAP-6`: exit 2, `1 ids a plan does not name though its ticket covers them`, `139.31 MARSHL-CAP-6`. An earlier run beside the suites exited 0 with two warnings that it timed out waiting for the ticket store, so it judged neither steward nor the guild.
- `ticket-trace`, after: exit 0, `ok` for each of the eight stations and the guild.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`: exit 0, `14803 passed, 17 skipped`, then `27 passed, 4 skipped`.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`: exit 0, `825 passed`.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources <name>` for `spec-lint`, `chain-completeness` and `deferred-work`: exit 0 each, and again after the two ledger rows were written.

### Not run or not verified

- `marshal adapters models --write` was not run by hand on this tree, since it asks each harness for its live model list. Its tests use a stand-in for that call.
- The full `pr-preflight`, `detectors-ci`, `spec_surface_check.py` and steward's two suites were not run.

## Second build, after the review of 2026-12-25

The review's findings F1 to F4 and its note on line numbers. `D` is `src/shared/packages/pyforge-doctor`.

| Finding | Implementation (file:line) | Executed Test / Command | Observed Result |
|---------|----------------------------|-------------------------|-----------------|
| F1: `bmad-drift` has a class for both files | `D/src/pyforge/doctor/sources/factory.py:1489`, and the same rows in `scripts/bmad_drift_check.py:359` | `D/tests/unit/test_sources_factory.py::test_the_files_marshals_adapters_commands_write_are_classified`, `::test_a_neighbour_of_marshals_adapters_files_is_still_uncovered` | red on the old rules, `11 failed`; then exit 0, `120 passed` in the file |
| F1: the two copies of the rows agree | the same | `tests/scripts/test_bmad_drift_check_tier3_classify.py` in `pyforge-guild` | exit 1 with the rows in `factory.py` alone, `1 failed, 53 passed`; then exit 0, `54 passed` |
| F1: on this tree | the same | `marshal adapters matrix pyforge-marshal`, a hand-made `model-lists/model-list-2026-12-25.json`, then `bmad-drift` | exit 0, no `uncovered`; with `model-lists/notes.json` beside them exit 2, `uncovered` for that file. The three files were removed. |
| F2: `guild` writes in the guild's initiative folder | `A:2313`, `A:2608` | the `guild` case of `TA::test_matrix_is_written_in_the_stations_initiative_folder` and of `TM::test_models_cli_writes_in_the_initiative_folder_and_a_later_day_compares_with_it` | exit 0; on a scratch copy with the three code files at `e68b3f6c`, `2 failed` |
| F2: the help names where each command writes, and `guild` | `A:372`, `A:377`, `A:402`, `A:405` | `TA::test_the_help_of_matrix_and_models_names_where_each_writes` | red before the texts changed, `2 failed, 161 passed`; then exit 0 |
| F3: AD-37 says what becomes of files in the old place | the architecture page, `:405` | a read of that line; no check reads it | the review's replacement text |
| F4 and the note | this file; Story 139.24's entry; `scripts/v6_planning_path_baseline.toml:217` | `scripts/v6_planning_path_check.py` | exit 0, `ok` |

### The other writers

The places in `P/src/pyforge/marshal/` that write a file whose path can lie under `projects/<slug>/planning-artifacts/`, as the first build's hand-back listed them, and what the review says of each.

- `cli/dispatch.py:3627`: the review: writes an existing v6 story spec and creates none. On this tree `ticket_initiative` finds each of the eight stations' initiatives, and that branch is for a station without one.
- `core/dispatch_spec_frontmatter.py:406`: rewrites a changed v6 story spec that exists. The review does not name it.
- `cli/challenge.py:519`: the folder is `[challenge].artifact_dir` under the station's project folder, `implementation-artifacts/egm` by default. The review does not name it.
- `cli/config.py:709`: the review: `config --materialize` takes the operator's path.
- `cli/benchmark.py:400`, `:560` and `:667`: write to the operator's `--output`, else to a default in the station's Tier-3 or initiative folder. The review does not name them.
- `cli/init.py:1854`: copies the seed files the policy names into a loop home. The review does not name the line; it says that `init` refuses when the project's `planning-artifacts` folder is absent (`cli/init.py:698-707`).
- `adapters/vcs_git.py:1609`: writes the resolution of a merge conflict at the conflicted path. The review does not name it.
- `adapters/vcs_git.py:1881`: writes the paths its caller hands it. The review does not name it.

The review names four more: `cli/refresh.py:177-180` acts on an existing v6 ledger, `core/dispatch_fleet.py:470` and `cli/config.py:607` build paths that are read, and `adapters smoke` creates `_bmad-output/planning-artifacts` in a throwaway home (`cli/adapters.py:1923` now), which waits on Story 139.24.

### Gates of the second build

- `RUN` with the seven test files of the first build: exit 0, `387 passed`. `RUN` with `tests/meta/test_skf_domain_skill.py` and `tests/meta/test_skill_follows_the_v7_store.py`: exit 0, `50 passed`.
- `tests/scripts/test_v6_planning_path_check.py` in `pyforge-guild`: exit 0, `80 passed`.
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `.pixi/envs/pyforge-guild/bin/python -m pyforge.doctor.sources <name>` for `bmad-drift`, `deferred-work`, `spec-lint`, `ticket-trace` and `hunk-survival`, and `scripts/v6_planning_path_check.py`: exit 0 each.
- `docs-currency`: exit 2. `docs/reference/judgement-vocabulary.md` has one stale source; this branch changes marshal's `core/verdict.py`, which is on its list. `docs/reference/roadmap.md` is stale against its generator. `docs/reference/station-cheat-sheet.md` read stale because the run had no environment on `PATH`; with `.pixi/envs/pyforge-guild/bin` on `PATH`, `scripts/docs_station_cli.py --check` exits 0.
- `prove-row DW-marshal-139-31-1 --station pyforge-marshal --per-hunk`: exit 0, `without-fix` fails, `with-fix` passes, two hunks inert (comments). It exited 1 on the second build's first commits: two help-text hunks of `cli/adapters.py` sat in a commit between the two that write the row's `fixed:` line. The lead rebuilt the commits on a new branch with those hunks in the commit that corrects the row, and once more to correct five commit messages; `git diff` printed nothing between the trees each time.

### Not run in the second build

- Marshal's and doctor's suites, steward's suites, `pr-preflight` and `detectors-ci`.

## Follow-ups

- `marshal adapters matrix` puts the host's name into the file name as `platform.node()` gives it, and doctor's drift check accepts letters, digits, `.`, `_` and `-` after a first letter or digit: on a host whose name is empty, starts with another character or holds a space, the command reports `clean` and `bmad-drift` then fails on the file as `uncovered` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:2327`). Severity: low.

## Review

Two rounds by one independent reviewer, who did not build the bug. The report is in the scratch folder `review-139-31` of this effort.

- Round 1, 2026-12-25, read `e68b3f6c..2ac93295` and ended with FAIL (code): doctor's drift check had no class for the two files, so a run of either command for marshal turned `bmad-drift` red. Three further findings were wordings. The second build answers the four.
- Round 2, 2026-12-25, read the second build's changes and ended with FAIL (wording): it found the code and the tests sound, each new test red with its rule gone, and `prove-row` at exit 0. Under the operator's rule of 2026-12-24 for this effort, the lead corrected the texts and closed the review. The reviewer did not read those corrections.

| Point of round 2 | What the lead did |
| --- | --- |
| C1, a host's name the rules refuse | the bullet under `Follow-ups` above |
| W1, W2, W3, three sentences of this file | the reviewer's text; W2 also says that the commits were rebuilt a second time |
| W4, a docstring of `test_sources_factory.py` | the reviewer's text |
| W5, five commit messages | the reviewer's texts, on rebuilt commits |

Verdict: closed by the lead under the operator's rule of 2026-12-24 for a review that fails on wording alone.
