---
title: "the roster-copy scan reads files that are not Python"
ticket: 5
status: in-review
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`. `W` is
`.github/workflows/pyforge-station-tests.yml`. `M` is
`src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py`. `SCAN` is
`pixi run --frozen -e pyforge-doctor python -m pytest T -q`. `mutate2.py`, `empty_rows.py`, `red_workflow.py`,
`stub_red2.py`, `select_proof.py` and `neighbour_twice.py` are scripts in the lane's scratch folder; the first four edit
a tracked file, run the tests and write the file back.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| V1 the test names the copies with no kept row | `T:263-276`, `T:393` | `empty_rows.py` (`TEXT_KEPT = {}`) | exit 1, `1 failed, 45 passed, 6 skipped`; the failure names `W:717`, `docs/governance/estate-skills.toml:19`, `src/platform/compose/compose.yml:243`, `consume-events-deployment.yaml:9`, the chart's `values.yaml:131`, `Sidebar.jsx:5`, `coverage-gates-matrix.yml:105` |
| V1 and passes with the rows | `T:191-209` | `SCAN` | exit 0, `88 passed` |
| V2 a name added to the roster turns it red | `T:503` | `mutate2.py`: `ninth` added to `stations` in `docs/governance/guild-roster.json` | exit 1; the seven kept files are named |
| V2 the roster drops `warden`, an end name of the copies | `T:503` | `mutate2.py`: `warden` taken from `stations` | exit 1; the seven kept files are named with a line |
| V2 a name taken from each of the four | `T:191-209` | `mutate2.py`: `scribe` taken from the compose list, the `Sidebar.jsx` list, the chart template and the workflow loop, one run each | exit 1 each; the edited file is named |
| V2 a name put after a kept list | `T:263-276` | `mutate2.py`: `ghost` after the compose list, `'ghost'` after the `Sidebar.jsx` list | exit 1 each; the edited file is named |
| V2 each kept copy is held at both ends | `T:263-276`, `T:532` | `SCAN`, test `test_a_kept_copy_outside_python_is_held_at_both_ends`, seven files by five changes | passed |
| V3 a planted YAML, JavaScript and shell copy is found and named | `T:446` | `SCAN`, test `test_the_text_scan_reads_code_and_configuration_in_its_folders_alone` | passed; its assertion lists `.github/workflows/ci.yml:1`, `src/web/Sidebar.jsx:2`, `scripts/run.sh:1` and five more |
| V4 a Markdown document is not read | `T:279-287` | the same test plants `docs/stations.md`; `mutate2.py` reads `*.md` and removes the suffix rule | passes unmutated; mutated, exit 1 with `docs/stations.md:1` in the found list |
| V5 doctor suites exit 0 | none | `pyforge-doctor-test`; `pyforge-doctor-live-test` | see Checks |
| The scan reads eight folders | `T:143`, `T:279-287` | the planted-tree test; `mutate2.py`: every folder read, and `tests/` taken out | passes unmutated; mutated, exit 1 each |
| A change under each folder starts doctor's live suite | `W:348`, `W:52`, `W:130`, `W:120`, `W:198`, `M:1614`, `M:1892` | `SCAN`, test `test_the_workflow_starts_doctors_live_suite_for_each_folder_the_text_scan_reads`; steward's `M` | passed; `72 passed` |
| The workflow's own selection picks that suite for each file the two scans read | `W` | `select_proof.py`: the real `changes` script, one added file per commit in a scratch repository | text files 3108 of 3108, Python files 3521 of 3521; exit 0 |
| The same selection on the base's workflow | none | `select_proof.py` with the workflow of `3b7fc7bb` | text files 2975 of 3108 (133 not: 87 under `docs-site/`, 25 `.github/`, 18 `tests/`, 3 `.agents/`), Python files 3519 of 3521 (`build-locally.py`, `test-recipes.py` not) |
| Row DW-doctor-89-5-2 | `T:398` | `pyforge steward preflight prove-row DW-doctor-89-5-2 --station doctor --per-hunk` | exit 0, proved: fails without the fix, passes with it, absent on `origin/main`; 12 workflow hunks `not-judged (not-python)` |

The `mutate2.py` run also took out, one at a time, `LEFT_OUT`, the lock-file rule and the symbolic-link check, and let
a `*Containerfile*` name of a document be read. Each of the 15 runs of that script gave exit 1.

### Red, then green

| Test | State of the tree for the red run | Red | Green (`SCAN`, or `M` for steward's) |
|------|-----------------------------------|-----|--------------------------------------|
| `held_at_both_ends` (`SCAN -k held_at_both_ends`) | the rows and `text_copies` of the first build | exit 1, `35 failed, 52 deselected` | exit 0, `88 passed` |
| `in_its_folders_alone` (`SCAN -k in_its_folders_alone`) | the scan of the first build | exit 1, `1 failed, 86 deselected` | exit 0, `88 passed` |
| `the_workflow_starts_doctors_live_suite` (`red_workflow.py`) | `W` of `3b7fc7bb` | exit 1, `1 failed, 87 deselected`; missing `.agents`, `.github`, `docs`, `docs-site`, `tests` | exit 0, `88 passed` |
| `every_copy_of_the_station_list_outside_python` (`empty_rows.py`) | `TEXT_KEPT = {}` | exit 1, `1 failed, 45 passed, 6 skipped` | exit 0, `88 passed` |
| the whole module (`stub_red2.py`) | `text_copies` and `text_sources` returning nothing | exit 1, `19 failed, 69 passed` | exit 0, `88 passed` |
| steward's `every_read_and_declared_glob_fires` | the eight folders declared in `M`, `W` not yet changed | exit 1, `1 failed, 71 passed` | exit 0, `72 passed` |
| steward's `every_read_and_declared_glob_fires` | `*.py` declared in `M`, `W` without it | exit 1, `1 failed, 71 passed`; `build-locally.py` does not match | exit 0, `72 passed` |
| steward's `docs_site_branch_selects` | the old expected set, `W` changed | exit 1, `1 failed, 2742 passed, 4 skipped` (the whole live suite); extra `pyforge-doctor-live-test` | `test_preflight_selection.py`: exit 0, `120 passed` |

The `held_at_both_ends` cases pass against the stub of `stub_red2.py`: each of them asserts that the row fails.

### Checks

`first` is the head `Hold each kept copy at both ends and read a fixed set of folders`; `second` is the head
`Name the workflow in DW-doctor-89-5-2 and expect doctor's live suite for docs-site`.

| Gate | Head | Exit | Output |
|------|------|------|--------|
| `detectors-ci` | second | 1 | `tea_playwright_check` (marshal 142.6; guild 1.2, 3.14, 4.15); `docs-currency`: `docs/reference/github-workflows.md` and `docs/reference/roadmap.md` stale against their generators |
| `detectors-ci` | first | 1 | the same two, and `hunk-survival-scope`: DW-doctor-89-5-2 named the trigger-map test as its one location, and its commit also changed `W` |
| `pyforge-steward-live-test` | first | 1 | `1 failed, 2742 passed, 4 skipped`: `docs_site_branch_selects`, extra `pyforge-doctor-live-test` |
| `docs-github-workflows -- --check` | the tree before `first`, without `*.py` | 1 | `[reference/github-workflows.md] STALE` |
| `pyforge-steward-live-test` | second | 0 | `2743 passed, 4 skipped`, then `75 passed` |
| `pyforge-doctor-live-test` | second | 0 | `1761 passed`, then `4 passed` |
| `pyforge-doctor-test` | first | 0 | `3637 passed` |
| `pyforge-steward-test` | first | 0 | `3066 passed, 3 skipped`, then `33 passed` |
| `lint-types` | second | 0 | |
| `ci-surface-gates-check` | second | 0 | |
| `prove-row DW-doctor-89-5-2` | second | 0 | proved |

### Not run or not verified

- The workflow was not run on GitHub.
- The selection run added one file per commit. No delete, rename or diff of several files was tried.
- What GitHub's own `**/*.py` does with a Python file at the root was not checked; `preflight_ci` does not match it.
- `docs-github-workflows` was not run to regenerate `docs/reference/github-workflows.md`, which this change makes stale.
- `spec_surface_check.py`, the full `pr-preflight` and the roadmap regeneration are the lead's and were not run.
- The suites of marshal, herald, atlas, warden, mason and scribe were not run.
- A word equal to a row's neighbour, put between that neighbour and the list, leaves the row green: `neighbour_twice.py`
  gave no finding in 14 of 14 cases.
- A comment edited next to a kept copy can change its row's neighbour: `The` in `estate-skills.toml`, `Drain` in
  `values.yaml` and `uniq` in the chart template are words of comments.
- An item added to the list in the chart's `values.yaml` below the comment after it leaves the row green;
  `src/platform/tests/test_celery_hardening_and_builds_pool.py:406` holds that list.
- The second scan does not read a list that another word breaks. One such list is `--cli` before each station in the root
  `Containerfile`; `tests/packaging/test_containerfile_gates_present.py` holds it.
- The second scan reads no file outside `TEXT_FOLDERS`. A sweep of 22,312 files outside them found runs of the eight
  names in `.dockerignore:216` (a comment), `presentations/` (30 lines), `_bmad-output/` (72), `archive/` (19) and
  `.claude/docs/` (1).
- Whether `docs/reference/roadmap.md` is stale on the base was not checked.
- DW-doctor-89-5-1 stays open.

## Review

2026-12-24, two independent reviews by one reviewer, who did not build it. The first, at `9cbcb4e4`, was `FAIL (code)`: a
kept copy was not held at its two ends, and the full local gate does not always run doctor's live suite. The Story went back and was
built again. The second, at `bf20ec52`: `PASS`, five minor findings, no blocker or major (every roster add, drop or rename turns all
seven rows red; 83 of 83 made changes to the files the scan reads select `pyforge-doctor-live-test`).

The lead then corrected the text the findings name: two sentences of the test's docstring, three lines of this file and one sentence
of the Dream's entry. The reviewer did not read those corrections. `DW-doctor-89-5-1` stays open.
