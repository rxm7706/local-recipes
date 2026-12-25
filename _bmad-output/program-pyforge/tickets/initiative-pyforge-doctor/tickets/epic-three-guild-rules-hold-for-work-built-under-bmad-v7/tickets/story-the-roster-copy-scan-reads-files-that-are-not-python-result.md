---
title: "the roster-copy scan reads files that are not Python"
ticket: 5
status: in-review
---

## Verification & AC Proof

`T` is `src/shared/packages/pyforge-doctor/tests/meta/test_no_unheld_copy_of_a_roster_list.py`. `SCAN` is
`pixi run --frozen -e pyforge-doctor python -m pytest T -q`. `mutate.py` is a script in the lane's scratch folder that
edits one tracked file, runs one test of `T` and writes the file back.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
|----|----------------------------|-------------------------|-----------------|
| V1 the test names the four copies with no kept row | `T:241-254` (scan), `T:361` (test) | `SCAN` with `TEXT_KEPT = {}` | exit 1, `1 failed, 42 passed, 1 skipped`; the failure names seven files at these lines: `.github/workflows/pyforge-station-tests.yml:702`, `docs/governance/estate-skills.toml:19`, `src/platform/compose/compose.yml:243`, `consume-events-deployment.yaml:9`, the chart's `values.yaml:131`, `Sidebar.jsx:5`, `coverage-gates-matrix.yml:105` |
| V1 and passes with the rows | `T:179-196` | `SCAN` | exit 0, `52 passed` |
| V2 a name added to the roster turns it red | `T:361`, `T:442` | `mutate.py`: `ninth` added to `stations` in `docs/governance/guild-roster.json` | exit 1; the seven kept files are named |
| V2 a name taken from the compose file | `T:186` | `mutate.py`: `scribe` taken from the `-Q` list | exit 1; `src/platform/compose/compose.yml` named |
| V2 a name taken from `Sidebar.jsx` | `T:193` | `mutate.py`: the `'scribe',` line taken out | exit 1; `Sidebar.jsx` named |
| V2 a name taken from the chart template | `T:188` | `mutate.py`: `"scribe"` taken from the `list` | exit 1; `consume-events-deployment.yaml` named |
| V2 a name taken from the workflow | `T:182` | `mutate.py`: `scribe` taken from the loop | exit 1; `pyforge-station-tests.yml` named |
| V3 a planted YAML, JavaScript and shell copy is found and named | `T:400` | `SCAN`, test `test_the_text_scan_names_code_and_configuration_and_reads_no_document` | passed; its assertion lists `ci/run.sh:1`, `deploy/values.yaml:2`, `images/Containerfile:1`, `web/Sidebar.jsx:2` |
| V4 a Markdown document is not read | `T:131-159`, `T:257` | the same test plants `docs/stations.md`; `mutate.py` adds `*.md` to `TEXT_FILES` | passes unmutated; mutated, exit 1 with `docs/stations.md:1` in the found list |
| V5 doctor suites exit 0 | none | `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`; `… pyforge-doctor-live-test` | exit 0, `3637 passed`; exit 0, `1725 passed` then `4 passed` (the second run of the live suite; see Checks) |

The same `mutate.py` run also took out, one at a time, each exclusion the tree test plants against: the three record
folders, `LEFT_OUT`, the lock-file rule and the symbolic-link check. Each of the four gave exit 1, with
`_bmad-output/policy.toml:1`, `docs/governance/fr-baseline.json:1`, `web/package-lock.json:1` and `link.yaml:2` in the
found list.

### Red, then green

| Run | State of the tree | Command | Result |
|-----|-------------------|---------|--------|
| red 1 | the first form of the tests, `text_copies` and `text_sources` returning nothing | `SCAN -p no:randomly` | exit 1, `16 failed, 31 passed` |
| red 2 | the scan written, `TEXT_KEPT = {}` | `SCAN -p no:randomly` | exit 1, `1 failed, 42 passed, 1 skipped` |
| red 3 | the committed tests, `text_copies` and `text_sources` stubbed to return nothing | `SCAN -p no:randomly` | exit 1, `19 failed, 33 passed` |
| green | the committed tree | `SCAN` | exit 0, `52 passed` |

Red 3's 19 failures: the live test, the ten read shapes, the tree test and the seven kept copies. The eight not-read
shapes pass against the stub.

### Checks

| Gate | Exit | Output |
|------|------|--------|
| `detectors-ci`, first run | 1 | `tea_playwright_check` (doctor 89.4 and 89.5, marshal 142.6, guild 1.2, 3.14 and 4.15) and `docs-currency` (`docs/reference/roadmap.md` stale against its generator) |
| `detectors-ci`, after doctor's `test-architecture.md` was regenerated | 1 | `tea_playwright_check` (marshal 142.6, guild 1.2, 3.14 and 4.15) and `docs-currency` (`docs/reference/roadmap.md`) |
| `pyforge-doctor-live-test`, third run, after that regeneration | 1 | `1 failed, 1724 passed`: `test_the_source_reads_a_report_for_each_initiative_of_this_repository`, `timed out waiting for ticket store`; the task stopped before its speed-budget part |
| `pyforge-doctor-live-test`, first run | 1 | `1725 passed`, then `1 failed, 3 passed`: `test_doctor_check_completes_within_the_five_second_budget`, median 5.88s of CPU against 5.0s, load average 19 |
| steward's `test_station_tests_trigger_map.py` with one trigger glob per suffix (reverted, not committed) | 1 | `2 failed, 70 passed` |
| `test_live_sources_ticket_trace.py` alone, after that run | 0 | `1 passed` |
| `test_check_speed_budget.py` alone, after that run | 0 | `4 passed` |
| `pyforge-doctor-live-test`, second run | 0 | `1725 passed`, then `4 passed` |
| `pyforge-doctor-test` | 0 | `3637 passed` |
| `pixi run --frozen -e pyforge-guild lint-types` | 0 | |
| steward's `test_station_tests_trigger_map.py` | 0 | `72 passed` |

### Not run or not verified

- A change to a file outside `doctor_live_paths` and the shared surface, which adds a copy, runs no doctor job in CI
  (row DW-doctor-89-5-2).
- The workflow was not run on GitHub.
- No mutation was run against each of the eight not-read shapes.
- `spec_surface_check.py`, the full `pr-preflight` and the roadmap regeneration are the lead's and were not run.
- The suites of the other stations were not run; steward's one test file named above was.
- The test matrices of the marshal and guild initiatives, which `tea_playwright_check` also names, were not regenerated.
- The second scan does not read a list that another word breaks. One such list is `--cli` before each station in the root
  `Containerfile`; `tests/packaging/test_containerfile_gates_present.py` holds it.
- `.dockerignore` is not read; a comment in it lists the eight station CLIs.
