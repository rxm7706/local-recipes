---
title: Kedro writes the Parquet cache
type: feature
ticket: 2
created: '2026-08-26'
status: done
baseline_revision: 9d3ad9105b
updated: '2026-08-26'
baseline_commit: 9d3ad9105b
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md
  - docs/dreams/pyforge-unifying-strategy.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Mode B (canopy:FR-47) has no named Kedro extract. Dashboards and autonomous SQL still have a hole toward OLTP for heavy tables.

**Approach:** In Atlas (the one Kedro home, canopy:AD-21), register named pipeline `query_plane_cache`. Catalog writes compressed Parquet under `data/primary/`. A scan of that file does not use an OLTP writer role. Refresh is Kedro, not Airflow, not `01_raw`.

## Acceptance Criteria

- Given the named pipeline, when `kedro run` (or SequentialRunner of that pipeline) completes, then the Parquet cache exists.
- Given a scan of that cache, when it runs, then it does not open an OLTP writer role.
- Given the refresh path, when reviewed, then it is not Airflow and not an `01_raw` folder tree.

## Boundaries & Constraints

**Always:** Write under `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/` literally. `BMAD_ACTIVE_PROJECT=pyforge-steward` only. Ledger key `34-2-kedro-writes-the-parquet-cache`. Catalog owns IO. Host never imports `pyforge.*`.

**Block If:** Airflow, `01_raw`, a second writable `.duckdb`, Mosaic as required, starting 34.3–34.5 in this spec, pandas SQL federation.

**Never:** `INSTALL` on boot. Vizro-ai. Eight Kedro projects. A ninth station.

</intent-contract>

## Tasks

- [x] Named `query_plane_cache` pipeline + catalog entries (`query_plane_estate_source`, `query_plane_estate`).
- [x] Scan helper that reads Parquet only (no OLTP writer DSN).
- [x] Tests: cache exists after run; scan unused writer DSN; no Airflow / `01_raw`.
- [x] Catalog prefix/count fixtures updated. Ledger → `done` via `sprint-ledger-sync`.

## Design notes

- Kedro is optional for extracts elsewhere; Atlas is the one home.
- Compression via Parquet `save_args` (zstd). Layout `data/<layer>/<name>/`.
- Reuse SequentialRunner in tests if a full `kedro run` CLI needs a pre-seeded source file.

## Verification

`pixi run -e pyforge-atlas -- pytest src/shared/packages/pyforge-atlas/tests/test_query_plane_parquet_cache.py src/shared/packages/pyforge-atlas/tests/catalog -q`

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `337b4af89f` (2026-08-26, "Merge pull request #868 from rxm7706/steward/34-2-kedro-parquet-cache"). Ledger row `34-2-kedro-writes-the-parquet-cache: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-one-query-plane/tickets/story-kedro-writes-the-parquet-cache-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`, `src/shared/packages/pyforge-atlas/conf/base/catalog.yml`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/query_plane_cache/__init__.py`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/query_plane_cache/nodes.py`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/query_plane_cache/pipeline.py`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/query_plane_cache.py`, `src/shared/packages/pyforge-atlas/tests/catalog/conftest.py`, `src/shared/packages/pyforge-atlas/tests/test_query_plane_parquet_cache.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 34.2)

As an operator,
I want a named Kedro pipeline to extract heavy tables to compressed Parquet,
So that dashboards and autonomous SQL hit the cache.

**Type:** feature • **Effort:** M • **Deps:** S-34.1 • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-19 / canopy:FR-47 • canopy:AD-22
**Given** the named pipeline **When** `kedro run` completes **Then** the Parquet cache exists
**And** a scan of it does not use the OLTP writer role
**And** refresh is not Airflow and not an `01_raw` folder tree

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `UNIFY-CAP-19`. Restored on the evidence of `archive-v6/epics.md` line 2331, the archived Story 34.2's `**FR/AD:**` field: spec-pyforge-unifying-strategy CAP-19 / canopy:FR-47 • canopy:AD-22
