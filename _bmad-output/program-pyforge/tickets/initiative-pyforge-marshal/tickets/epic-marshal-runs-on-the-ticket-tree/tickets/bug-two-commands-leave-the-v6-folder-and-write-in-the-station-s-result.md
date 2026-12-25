---
title: "two commands leave the v6 folder and write in the station's initiative"
ticket: 31
status: in-review
---

## Verification & AC Proof

`P` is `src/shared/packages/pyforge-marshal`, `A` is `P/src/pyforge/marshal/cli/adapters.py`, `TA` is `P/tests/unit/test_adapters_cli.py`, `TM` is `P/tests/unit/test_model_list_refresh.py`. `RUN` is `.pixi/envs/pyforge-marshal/bin/python -m pytest <files> -q -n 2 --no-header`, run from `P`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| MARSHL-CAP-6: `adapters matrix` writes `conformance/matrix/<hostname>.md` in the initiative folder, and no `projects/<slug>/planning-artifacts` exists after it | `A:2309`, `A:2323` | `RUN` with `TA::test_matrix_is_written_in_the_stations_initiative_folder` | exit 0 |
| MARSHL-CAP-6: the same, by the command on this tree | `A:2323` | `.pixi/envs/pyforge-marshal/bin/marshal adapters matrix pyforge-marshal --json`, then `ls -d _bmad-output/projects/*/planning-artifacts` | exit 0, no finding, `data.path` ends in `initiative-pyforge-marshal/conformance/matrix/FRAMEWORK-2024.md`; `ls` finds no such folder. The file was removed after the run. |
| MARSHL-CAP-6: `adapters models --write` writes `model-lists/` in the initiative folder, a later day's run compares with it, and no `projects/<slug>/planning-artifacts` exists after either | `A:2604`, `A:2637` | `RUN` with `TM::test_models_cli_writes_in_the_initiative_folder_and_a_later_day_compares_with_it` | exit 0 |
| MARSHL-CAP-6: `adapters matrix` of a slug that names no station writes no file and ends in a finding | `A:2309` | `RUN` with `TA::test_matrix_of_a_slug_that_names_no_station_writes_nothing_and_says_so` | exit 0 |
| MARSHL-CAP-6: the same, by the command on this tree | `A:2309` | `.pixi/envs/pyforge-marshal/bin/marshal adapters matrix acme --json` | exit 4, one finding, `MRS-MATRIX-002`, `'acme' names no initiative`; no `path` in `data`, six rows |
| MARSHL-CAP-6: `adapters models` of such a slug writes no file; with `--write` it ends in a finding | `A:2604`, `A:2610` | `RUN` with `TM::test_models_cli_of_a_slug_that_names_no_station_writes_no_snapshot`, `write` true and false | exit 0; `MRS-MDL-004` with `--write`, no finding without it |
| MARSHL-CAP-6: marshal:AD-37 names the new place | the architecture page, `:405` | `scripts/v6_planning_path_check.py` | exit 0, `ok` |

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
