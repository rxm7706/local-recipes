---
title: "adapters matrix and adapters models write in the initiative folder"
ticket: 31
status: done
---

## Verification & AC Proof

`P` is `src/shared/packages/pyforge-marshal`, `A` is `P/src/pyforge/marshal/cli/adapters.py`, `TA` is `P/tests/unit/test_adapters_cli.py`, `TM` is `P/tests/unit/test_model_list_refresh.py`. `RUN` is `<repository root>/.pixi/envs/pyforge-marshal/bin/python -m pytest <tests> -q`, run from `P`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| MARSHL-CAP-6: `adapters matrix` writes `conformance/matrix/<hostname>.md` in the initiative folder, `guild`'s among them | `A:2305`, `A:2319` | `RUN` with `TA::test_matrix_is_written_in_the_stations_initiative_folder` | exit 0 |
| MARSHL-CAP-6: `adapters models --write` writes `model-lists/` in the initiative folder, and a later day's run compares with it | `A:2600` | `RUN` with `TM::test_models_cli_writes_in_the_initiative_folder_and_a_later_day_compares_with_it` | exit 0 |
| MARSHL-CAP-6: `adapters matrix` of a slug that names no initiative writes no file and ends in a finding, `MRS-MATRIX-002` | `A:2305`, `A:2310` | `RUN` with `TA::test_matrix_of_a_slug_that_names_no_station_writes_nothing_and_says_so` | exit 0 |
| MARSHL-CAP-6: `adapters models` of such a slug writes no snapshot; with `--write` it ends in a finding, `MRS-MDL-004` | `A:2600`, `A:2606` | `RUN` with `TM::test_models_cli_of_a_slug_that_names_no_station_writes_no_snapshot` | exit 0 |
| MARSHL-CAP-6: the help of each command names where it writes | `A:365`, `A:399`, `A:408` | `RUN` with `TA::test_the_help_of_matrix_and_models_names_where_each_writes` | exit 0 |
| MARSHL-CAP-6: marshal:AD-37 names the place | the architecture page, `:401` | a read of that line; no check reads it | the line names `conformance/matrix/<hostname>.md` in the station's initiative folder, and `model-lists/` in the same folder |

### Not run

- `marshal adapters matrix` and `marshal adapters models --write` were not run by hand for this file: the second asks each harness for its live model list, and its tests use a stand-in for that call.

## Follow-ups

- `marshal adapters matrix` puts the host's name into the file name as `platform.node()` gives it, and doctor's drift check accepts letters, digits, `.`, `_` and `-` after a first letter or digit: on a host whose name is empty, starts with another character or holds a space, the command reports `clean` and `bmad-drift` then fails on the file as `uncovered` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:2327`). Severity: low.

## Review

Two rounds by one independent reviewer, who did not build the bug, on 2026-12-25. The second round found the code and the tests sound and ended on wording alone; the lead corrected the texts and closed the review, under the operator's rule of 2026-12-24 for a review that fails on wording alone.
