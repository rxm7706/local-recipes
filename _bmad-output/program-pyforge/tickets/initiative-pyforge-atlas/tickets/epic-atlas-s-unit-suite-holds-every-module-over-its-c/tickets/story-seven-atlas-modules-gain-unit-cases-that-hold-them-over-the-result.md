---
title: "Seven atlas modules gain unit cases that hold them over the coverage floor"
ticket: 1
status: done
baseline_revision: "872969b209b3f17eb2d0e085bb9231c12288a1ec"
---

# 61.1 result

ATLAS-REQ-5, ATLAS-REQ-17, ATLAS-REQ-68 and ATLAS-REQ-76. Minted 2026-12-27 on the operator's ruling of that date (the
atlas Dream's entry): raise the seven modules pull request 60's coverage gate found under the 80% unit floor with new
tests, as an atlas Story. Tests only; no module, threshold or floor exception changes. `T` is
`src/shared/packages/pyforge-atlas/tests/unit`, `F` is `src/shared/packages/pyforge-atlas/src/pyforge/atlas`.

The red: the full pre-flight at `350d78f0a` failed `pyforge-atlas-coverage-gate` with these seven under the floor
(log `pyforge-atlas-coverage-gate@pyforge-atlas.log` of that run).

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| publish, its package and its emitter | `F/publish/__init__.py:24`, `F/publish/emitter.py:115` (`emit_static_site`), `:192`, `:198`, `:220` | `T/test_publish_emitter.py:24`, `:30`, `:43`, `:54`, `:61`, `:75`, `:80`, `:88`, `:105`, `:110` | passed; 0% to 100% each |
| publish, its entry point | `F/publish/__main__.py:32` (`main`) | `T/test_publish_emitter.py:115`, `:130`, `:137` | passed; 0% to 95% (only the `__main__` guard, line 73, unrun) |
| The query-plane vectors writer | `F/query_plane_vectors.py:23`, `:60`, `:77` | `T/test_query_plane_vectors.py:134`, `:152`, `:159`, `:165`, `:171`, `:181`, `:189` (a fake writer, no `vss`) | passed; 31% to 100% |
| The legacy-surface registry | `F/parity/legacy_surface.py:114` (`view_by_name`) | `T/parity/test_legacy_surface_scope.py:72` | passed; 72% to 100% |
| The query-plane cache node | `F/pipelines/query_plane_cache/nodes.py:14` | `T/test_query_plane_parquet_cache.py:118` | passed; 75% to 100% |
| The trending hand-off entry point | `F/trending_candidates/handoff_main.py:109`, `:124` | `T/trending_candidates/test_handoff.py:476`, `:485` | passed; 76% to 84% |
| The gate | — | `pixi run --frozen -e pyforge-atlas pyforge-atlas-coverage-gate` after both suites | exit 0: "coverage gate OK for pyforge-atlas unit: 145 module(s) ≥ 80%" |
| Suites | — | `pyforge-atlas-test`, `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each (unit segment 3,405 passed, 19 skipped) |
| Lint | — | `ruff format` and `ruff check` on the five test files | 0 |

## Review

Review 1, 2026-12-28, an independent session: PASS. Every acceptance row's lines read as cited; the five files pass
(70 passed, 2 skipped, both older `vss` cases); 11 of 13 mutations of the source failed the tests; covers sit inside
Epic 61's and no initiative line changed.

| Finding | Severity | Answer |
| --- | --- | --- |
| The vectors writer's float casts went untested (`[1, 2] == [1.0, 2.0]`); dropping either cast passed | low | Fixed: `T/test_query_plane_vectors.py:134` and `:171` assert each value is a `float`; with either cast dropped, 1 failed |
| The default-seed case checked only that the file exists | low | Fixed: `T/test_publish_emitter.py:130` runs `main` without `--seed` and verifies the manifest's row count against the packaged seed |
| "without_vss" named no behaviour, and the case did not show that no writer opened | low | Fixed: both second-file cases, `T/test_query_plane_vectors.py:165` and `:189`, assert no writer was opened |
