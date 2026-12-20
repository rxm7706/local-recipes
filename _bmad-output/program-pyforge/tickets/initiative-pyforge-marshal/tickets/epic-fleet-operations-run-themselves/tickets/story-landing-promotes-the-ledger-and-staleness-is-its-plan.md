---
title: Landing promotes the ledger, and staleness is its own check
type: feature
ticket: 2
created: '2026-08-23'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
baseline_revision: 3ddd2f3cbdc4
---

<intent-contract>

## Intent

**Problem:** Ledger promotion after a story lands still depends on operator memory; ledger-vs-git drift (landed-but-unpromoted) is not a standalone check with direction (FR-136–FR-139, AD-71).

**Approach:** Wire mechanical ledger promotion into the landing path (deterministic trigger). Add a standalone check that reports ledger-vs-git drift per key WITH DIRECTION, reading merge history never the Tier-3 feed. Serialize concurrent promotions on the existing `FsPort.acquire_advisory_lock` (AD-42 — never a second lock). Regression-pin the already-shipped downgrade refusal.

## Acceptance Criteria

- Ledger promotion runs from landing itself (deterministic, never memory).
- Standalone check reports ledger-vs-git drift per key with direction (landed-but-unpromoted covered).
- Check reads merge history, never the feed.
- Concurrent promotions serialize on `FsPort.acquire_advisory_lock` (AD-42).
- Downgrade refusal remains regression-pinned (not rebuilt).

## Boundaries & Constraints

**Never:** Second lock implementation. Never `scripts/bmad-switch`. Surface: `cli/land.py`, `scripts/promote_sprint_status.py`, `pyforge.doctor.sources` (ledger direction).

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py`
- `scripts/promote_sprint_status.py`
- Doctor ledger-direction source under `pyforge.doctor.sources`
- Tests under marshal / doctor packages as appropriate

## Verification

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`
- Relevant doctor source tests if ledger-direction lands there

## Auto Run Result

Status: done — merged PR #657 as 7c126bc39de
Verification:
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — 5751 passed
- doctor ledger-direction + registry + ledger unit — 41 passed
- Full doctor suite (not slow) — passed
Implemented:
- `cli/land.py::_promote_sprint_ledger` (FR-136/FR-139) on already-landed + merge paths
- `scripts/promote_sprint_status.py` advisory lock via LocalFs when importable
- `pyforge.doctor.sources.ledger.gather_direction` (FR-137/FR-138)
- Downgrade refusal regression-pinned in marshal unit tests

## Criteria from v6 epics.md (Story 15.2)

**Type:** feature • **Effort:** M • **Deps:** none • **FR/AD:** FR-136, FR-137, FR-138, FR-139 (lock residual); AD-71 — realizes spec-sprint-status-auto-promote CAP-1..CAP-4 (named explicitly in that Spec's own memlog as this story)
**Surface:** `cli/land.py`, `scripts/promote_sprint_status.py`, `pyforge.doctor.sources` (ledger direction)
**Given** a story landing **Then** ledger promotion runs mechanically from the landing
itself (deterministic trigger, never memory); a standalone check reports ledger-vs-git drift
per key WITH DIRECTION (the landed-but-unpromoted direction story-status does not cover),
reading merge history never the feed; concurrent promotions serialize on a lock (reusing the shipped `FsPort.acquire_advisory_lock` primitive, AD-42 — never a second lock implementation); the
already-shipped downgrade refusal is regression-pinned, not rebuilt.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-231`, `MARSHL-CAP-232`, `MARSHL-REQ-158` (FR-136), `MARSHL-REQ-159` (FR-137), `MARSHL-REQ-160` (FR-138) and `MARSHL-REQ-161` (FR-139). Restored: `MARSHL-CAP-231` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `CAP-1..CAP-4`); `MARSHL-CAP-232` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `CAP-1..CAP-4`); `MARSHL-REQ-158` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `FR-136`); `MARSHL-REQ-159` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `FR-137`); `MARSHL-REQ-160` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `FR-138`); `MARSHL-REQ-161` from `archive-v6/epics.md` line 3173 (Story 15.2's `**FR/AD:**` line: `FR-139`).
