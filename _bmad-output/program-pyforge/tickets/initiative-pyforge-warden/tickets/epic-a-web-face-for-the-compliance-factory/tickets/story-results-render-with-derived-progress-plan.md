---
title: "Results render with derived progress"
type: feature
ticket: 2
created: '2026-08-22'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Async compliance jobs need operator-visible progress that cannot lie
(no phase picking its own number), and report/SBOM retrieval that reuses the
engine/CLI outputs stored by 8.1.

**Approach:** Keep `phases.PHASES` + `advance()` as the sole phase clock; status
JSON exposes `phase`/`progress` derived from `phase_index`; report endpoint
returns stored report/SBOM JSON. Unit tests prove monotonic phase guard and
keys-not-blobs task signature.

## Boundaries & Constraints

**Always:**
- Progress = phase_index / len(PHASES); never a free-form percent from a phase.
- Reports come from engine output already persisted on the job — no second analyzer.

**Never:**
- Let a phase set its own progress number.
- Reimplement SBOM/vuln renderers in the web face.

## I/O & Edge-Case Matrix

| Scenario | Input | Expected | Error Handling |
|----------|-------|----------|----------------|
| Out-of-order advance | advance(scan) at 0 | RuntimeError phase guard | fail loud |
| Complete job | advance past last | RuntimeError already complete | fail loud |
| Report before success | status != succeeded | 409 | JSON error |

</intent-contract>

## Code Map

- `src/platform/compliance_face/phases.py`
- `src/platform/compliance_face/views.py` (status/report)
- `src/platform/tests/test_compliance_face_phases.py`

## Tasks

- [x] Phase guard + derived progress
- [x] Status/report endpoints
- [x] Unit tests without pytest-django

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-warden pyforge-warden-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `b3d9c37fb4` (2026-08-22, "Merge pull request #637 from rxm7706/warden/8-2-results-render-with-derived-progress"). Ledger row `8-2-results-render-with-derived-progress: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `src/platform/compliance_face/__init__.py`, `src/platform/tests/test_compliance_face_phases.py`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 8.2)

**Type:** feature • **Effort:** M • **Deps:** S-8.1 • **FR/AD:** spec-compliance-factory-web-face CAP-2
**Given** engine output **Then** SBOM + vuln/license/currency reports render byte-equal to
the CLI on the same input, and progress derives from phase position (`_phase_guard`
pattern — monotonic by construction, no phase chooses its own number).

## Covers (v7 ids)

Added 2026-12-18 by warden Story 39.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `WARDEN-REQ-47` (FR-47). Restored: `WARDEN-REQ-47` by operator ruling 2026-12-18 (dq), 'Accept, CAP-10 to Epic 5 (Recommended)', on the proposal's evidence: the PRD's FR-47 (`prd-pyforge-warden-2026-07-14.md` line 1347) says it shipped by Epic 8 (Stories 8.1–8.2).
