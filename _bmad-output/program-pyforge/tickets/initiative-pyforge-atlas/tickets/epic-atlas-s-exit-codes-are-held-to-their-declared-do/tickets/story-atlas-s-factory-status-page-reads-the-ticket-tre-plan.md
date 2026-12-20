---
title: "54.2: Atlas's factory-status page reads the ticket tree"
type: chore
ticket: 2
created: '2026-12-17'
status: done
spec: spec-pyforge-atlas
difficulty: 'low'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/contract.md", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/__init__.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/static_export.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/conftest.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_dryrun.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_e2e.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_provenance.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_vizro_static_export.py", "src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_vizro_static_export_flag.py", "src/shared/packages/pyforge-atlas/tests/unit/test_board_projections.py", "src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_app.py", "src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_factory_status.py", "src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_static_export.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/archive-v6/epics.md
  - docs/dreams/pyforge-atlas.md
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings: []
deferred:
  - summary: >-
      `tests/durations/pyforge-atlas-live.json` keeps about twenty ids of the tests this Story removed or renamed and
      lacks the new ones; the durations check still passes, so the file only waits on steward's next duration refresh.
    evidence: |-
      2026-12-17, the separate review of Story 54.2 (its third deferral); the owner is steward's duration refresh.
      `tests/durations/pyforge-atlas-live.json` lines 563 to 578 name `test_default_paths_shape`,
      `test_read_epics_status_*` and `test_read_sprint_status_*`, which the Story removed, and lines 81 to 87 the dryrun
      ids it renamed; `tests/scripts/test_durations_files.py` passed (5) on the lane.
    location: tests/durations/pyforge-atlas-live.json:564
    severity: low
  - summary: >-
      An initiative ticket whose `status` is a YAML list renders the factory-status row text `['a', 'b']`, because the
      row casts the status with `str()`, a cast carried over from the retired epics reader.
    evidence: |-
      2026-12-17, the separate review of Story 54.2 (its fourth deferral, older than the Story); the owner is atlas.
      `factory_status.py` returns `str(status)` for the initiative row; the row is never `None`, so nothing is needed
      unless the page should refuse a status that is not a scalar.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/factory_status.py:106
    severity: low
---

<intent-contract>

## Intent

**Problem:** The conversion moved atlas's v6 sprint ledger and `epics.md` under `archive-v6/`, so atlas's factory-status page
finds neither and lists its build-stamp row only. The page reads a record the estate no longer runs on.

**Approach:** The page takes one `planning_root` (the repository root a tree is read from) and builds its frame from the
ticket tree: the build stamp (row 0, AD-17), one row for each ticket `pyforge.core.ticket_tree.read_statuses(root, "atlas")`
returns, then the initiative ticket's own `status`. The tests build their fixtures with the testing kit's ticket store.

Ticket: entry 2 of `tickets/tickets.toml` in this epic. Closes DW-steward-165-6. No capability text moves.

## Boundaries & Constraints

**Always:**
- The build stamp stays row 0 of the frame and of the page's card (AD-17); the status column keeps its text `cellDataType` pin.
- A tree that is absent or does not parse, or an initiative ticket with no status, adds no row, never a crash or a literal `None`.
- The loader hardening of `_StrictSafeLoader` stays, for the initiative ticket's frontmatter.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never edit `pixi.toml`, `docs/how-to/pixi-tasks.md`, a `SPEC.md`, a memlog, a Dream or a `tickets.toml`.
- Never write a store path literal in `src/`: the folder comes from `pyforge.core.planning_store.initiative_dir`.

## Acceptance Criteria

**Given** `_default_paths()` names the v6 ledger and epics file the conversion moved, so `build_factory_status_frame` finds
neither and the page lists its build-stamp row only
**When** `build_factory_status_frame`, `_factory_page`, `build_dashboard` and the static export take one `planning_root`, and the
frame is the build stamp, one row for each ticket `read_statuses` returns (`source` `ticket-tree`, `artifact` `ticket`, `key`
the ref, `status` the status), then one row for the initiative ticket's `status` (`source` the file's name, `artifact`
`frontmatter`, `key` `status`), on the same four `FRAME_COLUMNS`
**Then** a store built with `build_store` (one `atlas` initiative with `status: in-progress`, two epics, entries `done`,
`in-progress` and `backlog`) gives a frame whose first row is the build stamp, whose ticket rows equal `read_statuses` by ref
and status in order, and whose last row is the initiative's status; a frame from an empty `tmp_path` is the build-stamp row
alone with no `None`; a frame with no `planning_root` has a row for ticket `54.1` with status `done` and as many ticket rows
as `read_statuses(repo_root, "atlas")` returns
**And** the six atlas rows of `scripts/v6_planning_path_baseline.toml` are gone and `v6-planning-path-check` exits 0; the
`git grep` for the two path names and `_default_paths` in atlas lists nothing; `test_public_contract.py`, the two cross-station
ratchets and `dashboard-dryrun` pass

## Verification

Logs under `/home/rxm7706/.cache/pyforge-wave2-work/w3-atlas-54-2/`. The lead's environments, by absolute path, with this lane's
`src` on `PYTHONPATH` (`env.sh`); never `pixi run` in the lead worktree.

- Red first. The new unit tests on the unchanged tree: 8 failed, 9 passed (`red-unit-54-2.log`; seven fail with
  `TypeError: ... unexpected keyword argument 'planning_root'`, the default-root one with `KeyError: '54.1'` because the
  unchanged page found no ticket). The integration tests on the three source files restored to `HEAD`: 14 failed, 49 errors,
  139 passed (`red-integ-54-2.log`). The sources were put back from `keep/` straight after.
- Green. The four named unit modules: 181 passed (`green-unit-54-2.log`). The `dashboard-dryrun` command (the integration
  folder, as the task runs it): 202 passed, exit 0 (`green-dryrun-54-2.log`).
- `v6_planning_path_check.py` exits 1 with 6 stale entries and 1 reference of mine outside the baseline before the rows
  went, exits 0 after (`v6check-before-baseline-edit.log`, `v6check-after-baseline-edit.log`).
- `test_public_contract.py` 17 passed. `test_station_exclusions_only_shrink.py` (core env) 18 passed
  (`ratchet-core-54-2.log`). `test_station_tests_trigger_map.py` (steward env) 69 passed (`ratchet-steward-54-2.log`).
  `test_planning_store_has_one_resolver.py` 15 passed. `ruff check`, `ruff format --check` clean; `mypy -p pyforge.atlas` no
  issues in 143 files (`mypy-54-2.log`).
- Station suite, both halves, on the final commit (`end-*.log`; package half = unit and meta then integration, live half
  likewise): 3052 passed, 19 skipped and 53 passed, 5 skipped; 382 passed and 166 passed; no failing id. At the start commit
  (`start-*.log`): 1 failed (`policy_gate/test_policy_gate.py::test_unused_dep_fixture_yields_hygiene_finding_in_report`),
  3048 passed, 20 skipped; 53 passed, 5 skipped; 359 passed, 28 skipped; 166 passed. That one id and the live half's skips
  followed the `PATH`, not the code: the start run had no environment `bin` on it, the end run had (the tools those tests
  look for), so no new failing id and no id repaired by this Story.
- Measured against the Story's Given: `read_statuses(root, "atlas")` returns 183 tickets, not 182 (the churn Stories were
  minted since); `test_dashboard_factory_status.py` held 20 tests; the dryrun module named the two paths on 27 lines.

## Result

Built. The lead session still has to edit `pixi.toml`'s `dashboard-dryrun` description and regenerate
`docs/how-to/pixi-tasks.md` (the new sentence is in the hand-back), and reconcile the Surface. Its review is a separate session's.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, four low deferrals. As the reviewer
  measured: the four named unit modules 181 passed and the `dashboard-dryrun` folder 202 passed, as the build measured;
  atlas's `tests/meta` 79 passed; the two cross-station ratchets 18 and 69 passed; `v6_planning_path_check.py` exit 0;
  15 mutants, 13 killed and 2 survived (M08 and M19, the first two deferrals). On the real tree the frame held 185 rows:
  the build stamp, the 183 tickets `read_statuses` returns, in its order, and the initiative's `in-progress`.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the `live_tree` mark stays and the catch widened to `OSError` and `UnicodeDecodeError` stands;
  the review's first two deferrals were fixed at integration rather than deferred (`6b6c5788fe`: the real-tree test
  compares every ticket key in order, and two tests hold the read-error catches, a `tickets.toml` that is not UTF-8 and
  an initiative ticket that is a directory); `pixi.toml`'s `dashboard-dryrun` description says the page reads atlas's
  ticket tree (`c8ae8d5317`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `3549f08027` (lane commits
  `d86b3073f3` and `1141672350`), then `c8ae8d5317` and `6b6c5788fe`. Epic 54's ticket reads `done` with this close.
- Open: two low deferrals (above), the stale ids of `tests/durations/pyforge-atlas-live.json` and the `str()` cast of
  a status that is not a scalar. DW-steward-165-6, the row this Story closes, is resolved in the wave's closeout.

## Covers

This Story's entry in the Epic's `tickets.toml` covers `ATLAS-CAP-8` and `ATLAS-CAP-69`; the Epic declares both (added by atlas Story 58.2, 2026-12-18, which also adds the `ATLAS-CAP-8` line to the Epic's requirements).
