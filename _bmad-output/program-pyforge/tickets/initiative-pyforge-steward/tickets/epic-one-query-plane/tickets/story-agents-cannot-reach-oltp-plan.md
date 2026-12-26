---
title: Agents cannot reach OLTP
type: feature
ticket: 4
created: '2026-08-26'
status: done
baseline_revision: 9d3ad9105b
updated: '2026-08-26'
baseline_commit: 9d3ad9105b
context:
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** DB-GPT Text-to-SQL still registers Django PostgreSQL as the estate datasource. Hallucinated SQL can hit OLTP.

**Approach:** Estate read DSN is the query plane (`duckdb:` / `parquet:` / `atlas.duckdb`). A gate fails OLTP / `langflow_schema` writer URLs. Langflow estate RAG env matches. Host never imports `pyforge.*`.

## Acceptance Criteria

- Given platform Langflow / DB-GPT config, when the gate runs, then the estate read DSN is the plane.
- Given an OLTP DSN for Text-to-SQL, when the gate runs, then it fails.

## Boundaries & Constraints

**Always:** Ledger `34-4-agents-cannot-reach-oltp`. `LANGFLOW_DATABASE_URL` stays Langflow's own metadata schema.

**Never:** `pyforge.*` under `src/platform/`. Slice 3. Mosaic required.

</intent-contract>

## Tasks

- [x] `config/estate_dsn.py` gate + `QUERY_PLANE_ESTATE_DSN`.
- [x] DB-GPT register payload uses the plane.
- [x] Tests: plane DSN ok; postgres OLTP fails.
- [x] Ledger → `done` via `sprint-ledger-sync`.

## Verification

`pixi run -e python-agent-platform -- pytest src/platform/tests/test_estate_dsn_is_plane.py src/platform/dbgpt_integration/tests.py -q`

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `bddffa21f4` (2026-08-26, "Merge pull
request #870 from rxm7706/steward/34-4-agents-cannot-reach-oltp"). Ledger row `34-4-agents-cannot-reach-oltp: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only —
see the landing commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 34.4)

As a platform operator,
I want DB-GPT and Langflow estate reads pointed at the plane,
So that hallucinated SQL cannot hit the system of record.

**Type:** feature • **Effort:** M • **Deps:** S-34.2 • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-19 / canopy:FR-49 • canopy:AD-22
**Given** platform Langflow / DB-GPT config **When** the gate runs **Then** the estate read DSN is the plane (cache / views / optional HTTP face)
**And** an OLTP DSN for Text-to-SQL fails the test

## Covers

The entry covers `UNIFY-CAP-19`.
