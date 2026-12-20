---
title: '41.3: Stale pointers and off-convention layouts are corrected'
type: chore
ticket: 3
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want the `PROJECTS.md` Dream pointers, CLAUDE.md's sync-section path, and two off-convention directory shapes fixed, So that content that is correct stops being reached by a wrong name or path.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `41-3-stale-pointers-and-off-convention-layouts-are-corrected`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / S-41.1.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-73` ← `spec-bmad-output-hygiene CAP-7`.

## Acceptance Criteria

- Given two `PROJECTS.md` Dream pointers resolved to a renamed or deleted file, CLAUDE.md named a stale `local-recipes` path, marshal's brief sat loose, and herald's brief/ architecture dirs carried a retired slug When this story lands Then both Dream pointers resolve to an existing `type: dream` file And CLAUDE.md matches where `bmad_drift_check.py`/`pixi.toml`/`fleet_scan` actually read from And marshal's brief is sharded to `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/brief-pyforge-marshal-2026-07-25/brief-pyforge-marshal-2026-07-25.md` and herald's dirs carry the station slug

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| two `PROJECTS.md` Dream pointers resolved to a renamed or deleted file, CLAUDE.m | this story lands | both Dream pointers resolve to an existing `type: dream` file | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 41.3 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `c2ddf90422` (2026-09-02, "steward: Story 41.3 follow-up review — tighten the governance gates"); also `ae362fa188` (2026-09-02, "steward: Story 41.3 — record the review triage and close the spec"); also `3c249d6f0f` (2026-09-02, "steward: Story 41.3 review pass — the `stale` back-fill returns as a changeset"). Ledger row `41-3-stale-pointers-and-off-convention-layouts-are-corrected: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-data-safety/tickets/story-scribe-ddl-moves-into-the-changelog-plan.md`, `src/platform/db/README.md`, `src/platform/db/changelog/changes/pyforge-scribe-4-graph-nodes-stale-column.sql`, `src/platform/db/changelog/db.changelog-master.yaml`, `src/platform/db/create_app_role.sql`, `src/platform/db/sqlmigrate-map.yaml`, `src/platform/tests/policy/test_liquibase_ddl_governance.py`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_pg.py`, `src/shared/packages/pyforge-scribe/tests/unit/conftest.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 41.3)

As a fleet operator,
I want the `PROJECTS.md` Dream pointers, CLAUDE.md's sync-section path, and two
off-convention directory shapes fixed,
So that content that is correct stops being reached by a wrong name or path.

**Type:** docs • **Effort:** M • **Deps:** S-41.1 • **FR/AD:** spec-bmad-output-hygiene CAP-7, CAP-8, CAP-9, CAP-10
**Given** two `PROJECTS.md` Dream pointers resolved to a renamed or deleted file, CLAUDE.md
named a stale `local-recipes` path, marshal's brief sat loose, and herald's brief/
architecture dirs carried a retired slug **When** this story lands **Then** both Dream
pointers resolve to an existing `type: dream` file
**And** CLAUDE.md matches where `bmad_drift_check.py`/`pixi.toml`/`fleet_scan` actually read
from
**And** marshal's brief is sharded to `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/brief-pyforge-marshal-2026-07-25/brief-pyforge-marshal-2026-07-25.md` and
herald's dirs carry the station slug
**Status:** done — shipped `f7654a4c70` (MARSHL-CAP-73, folded in unnamed in its subject),
`207f1d43c8` (CAP-8 + CAP-9) and `cc6db24346` (MARSHL-CAP-10). **MARSHL-CAP-8 carries a reverted-work
note kept deliberately for the record:** a relocation *"was executed, then reverted in full
… before this branch went anywhere"* — the 13 factory docs were never misfiled; CLAUDE.md
was simply stale

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-73` and `MARSHL-CAP-74`. Restored: `MARSHL-CAP-73` from `archive-v6/epics.md` line 5900 (Story 41.3's `**FR/AD:**` line: `spec-bmad-output-hygiene CAP-7`); `MARSHL-CAP-74` from `archive-v6/epics.md` line 5900 (Story 41.3's `**FR/AD:**` line: `CAP-9`).
