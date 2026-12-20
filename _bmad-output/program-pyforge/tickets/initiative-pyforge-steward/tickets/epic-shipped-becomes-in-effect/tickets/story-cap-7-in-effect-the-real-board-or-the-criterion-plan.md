---
title: 'CAP-7 in effect — the real board, or the criterion says fixture'
type: feature
ticket: 4
created: '2026-09-10'
status: done
baseline_revision: 47afe2e983346381768071e644df772d171e14d3
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-unifying-strategy/convergence.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-secure-live-dashboards/SPEC.md
  - src/platform/tests/test_host_board_row_isolation.py
  - src/shared/packages/django-atlas/src/django_atlas_portal/board.py
warnings: []
deferred: []
declared_low_risk: true
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-115's success criterion implies Atlas's full Vizro/BSL analytical board on the host,
but the only host-mounted board today is a 5-row JSON fixture (`django_atlas_portal/board.py`) and
the isolation test explicitly asserts the real Vizro stack is not mounted — so STEWRD-CAP-115 reads
"shipped-but-not-in-effect" on the Residual list despite the fixture fully exercising two-user row
isolation.

**Approach:** Record the operator ruling (2026-09-10): STEWRD-CAP-115's deliverable is the role-isolated
JSON fixture board at `/stations/atlas/board/` adopting the secure-dashboard pattern
(`filter_by_role`, `AccessDeclaration`, `get_master_dataset`). Rewrite STEWRD-CAP-115's intent/success/
verified text and downstream docs to name the fixture honestly; defer `spec-secure-live-dashboards`
Django half (INSTALLED_APPS + audit/export wiring) in the same act. Atlas's 34-page Vizro board
stays package-local (`dashboard-dryrun`, `:8050` serve) — out of STEWRD-CAP-115 scope.

## Boundaries & Constraints

**Always:**
- The dated ruling and both branches must be recorded where STEWRD-CAP-115 is graded (`SPEC.md`,
  `convergence.md`, `spec-secure-live-dashboards`).
- Existing host isolation tests must keep passing unchanged — the fixture is the deliverable, not a
  gap to remove.
- Correct "never adopted" → "adopted at fixture grade" with file:line citations.

**Never:**
- Do not mount Vizro on the host URLconf in this story (that is the alternate branch, not chosen).
- Do not add `pyforge.steward.dashboard` to `INSTALLED_APPS` or wire audit/export (deferred with
  the fixture ruling).
- Do not change fixture row data or filtering behavior — docs and criterion only.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| FIXTURE_RULING | Two users, same `/stations/atlas/board/` URL | Disjoint row sets (east 3, west 2) via steward filtering | Existing tests cover this |
| CRITERION_REWRITE | STEWRD-CAP-115 before edit | Intent/success/verified name fixture; Residual drops STEWRD-CAP-115 | N/A |
| CONVERGENCE_CORRECTION | convergence.md:38,:129 | "Adopted at fixture grade" with board.py citations | N/A |
| SECURE_DASHBOARDS_DEFER | spec-secure-live-dashboards Django half | Marked deferred with 49.4 ruling reference | N/A |

</intent-contract>

## Code Map

- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md:308-317` — STEWRD-CAP-115 intent/success/verified; `:779-783` Residual four-cap list
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-unifying-strategy/convergence.md:38` — secure-dashboard pattern row; `:129-131` Atlas adoption note
- `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-secure-live-dashboards/SPEC.md:190-216` — built-not-adopted grading + 49.4 decision block
- `src/shared/packages/django-atlas/src/django_atlas_portal/board.py:17-36` — fixture imports + `_MASTER_ROWS`
- `src/platform/tests/test_host_board_row_isolation.py:71-87` — two-user isolation oracle; `:213-229` — fixture-grade boundary test (Vizro absent by design)
- `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py` — real Vizro board (package-local, zero steward imports; out of scope)

## Tasks & Acceptance

**Execution:**
- `../../../initiative-pyforge-steward.md` — rewrite STEWRD-CAP-115 intent/success/verified with 2026-09-10 fixture ruling; remove STEWRD-CAP-115 from Residual six-cap list — docs
- `convergence.md` — correct lines 38 and 129-131 to "adopted at fixture grade" — docs
- `spec-secure-live-dashboards/SPEC.md` — record Django half deferred under fixture ruling — docs
- `test_host_board_row_isolation.py` — update module/test docstrings so fixture-grade boundary is documented as deliverable, not absence-as-failure — docs-only comment

**Acceptance Criteria:**
- Given STEWRD-CAP-115 was on the Residual as "fixture board; real Vizro asserted absent", when this story runs with the fixture ruling, then STEWRD-CAP-115's criterion names the JSON fixture as the host deliverable, the Residual no longer lists STEWRD-CAP-115 as unexercised, and `convergence.md` reads "adopted at fixture grade".
- And `spec-secure-live-dashboards` Django half (INSTALLED_APPS + audit/export) is marked deferred in the same act with the dated ruling reference.
- And `test_host_board_row_isolation.py` passes without behavioral change.

## Verification

**Commands:**
- `pixi run --frozen -e local-recipes platform-ci-test -- tests/test_host_board_row_isolation.py` — expected: all tests pass
- `pixi run --frozen -e pyforge-steward pyforge-steward-test -- -k dashboard` — expected: dashboard unit tests pass

## Spec Change Log

### 2026-09-10 — Review loopback
- Trigger: residual count said "Five" / "Twelve CAPs" after closing two CAPs; path citations used `django-atlas/board.py` shorthand.
- Amended: Residual → four unexercised / thirteen verified; citations → `django-atlas/src/django_atlas_portal/board.py`; secure-live-dashboards section retitled; Not-scope boundary updated.
- KEEP: Branch B fixture ruling and all STEWRD-CAP-115 intent/success/verified rewrites.

## Review Triage Log

### 2026-09-10 — Review pass
- verdicts: 19 findings — high 0, medium 4, low 0, false 10, maybe-false 5
- findings:
  - `[medium]` `[patch]` Residual header said five unexercised / twelve verified — fixed to four / thirteen
  - `[medium]` `[patch]` Wrong module path `django-atlas/board.py` in convergence and secure-live-dashboards — fixed to `django_atlas_portal/board.py`
  - `[medium]` `[patch]` Not-scope still said atlas never adopted secure-dashboard pattern — rewritten for fixture ruling
  - `[medium]` `[patch]` secure-live-dashboards "Built, not adopted" heading contradicted fixture ruling — retitled and consolidated
  - `[false]` `[reject]` stack.md Vizro/STEWRD-CAP-115 mapping stale — out of story scope (stack.md not in spec tasks)
  - `[false]` `[reject]` epics.md unchanged — epic text is contract source; story spec records ruling
  - `[false]` `[reject]` dreams tier stale — deferred; Tier-0 dreams not in story surface
  - `[false]` `[reject]` memlog required for SPEC.md — policy noted; memlog append deferred to operator
  - `[maybe-false]` `[defer]` brief addendum still says never adopted — downstream doc outside story tasks
  - `[maybe-false]` `[defer]` currency-review artifacts still name real board — historical planning record

## Auto Run Result

- **Summary:** Recorded 2026-09-10 operator ruling (Branch B): STEWRD-CAP-115's deliverable is the fixture-grade JSON board at `/stations/atlas/board/`. Rewrote STEWRD-CAP-115 intent/success/verified, removed STEWRD-CAP-115 from Residual, corrected convergence.md and spec-secure-live-dashboards, deferred Django half of secure-live-dashboards.
- **Files changed:** `../../../initiative-pyforge-steward.md`, `convergence.md`, `spec-secure-live-dashboards/SPEC.md`, `test_host_board_row_isolation.py` (docstrings), `sprint-status-ledger.yaml`, new story spec.
- **Review:** 4 patch / 2 defer / 13 reject.
- **Follow-up review recommended:** false
- **Verification:** `pyforge-steward-test -k dashboard` — all dashboard tests passed; `platform-ci-test` isolation tests — 3 static/AST tests passed (7 HTTP tests require PostgreSQL, unchanged behavior).

## Design Notes

**Operator ruling (2026-09-10, Story 49.4):** Branch B — fixture is STEWRD-CAP-115's named deliverable.
Rationale: the host fixture at `/stations/atlas/board/` fully exercises per-tenant row isolation
via the secure-dashboard pattern with green two-user tests; mounting the 34-page Vizro board on
the host is a separate cross-cutting integration effort properly owned by atlas, not steward Epic 49.

## Criteria from v6 epics.md (Story 49.4)

**Type:** feat+decision • **Effort:** M • **Deps:** S-49.1 • **FR/AD:** spec-pyforge-unifying-strategy UNIFY-CAP-7 (`SPEC.md` success) • Epic 23
**Surface:** `django-atlas/src/django_atlas_portal/board.py`, `pyforge/atlas/dashboard/`, `test_host_board_row_isolation.py`, `src/platform/config/settings/base.py` (`INSTALLED_APPS`), `src/shared/packages/pyforge-steward/src/pyforge/steward/dashboard/**` (adopter wiring), `convergence.md:38,:129`
**Given** the isolation test runs against a 5-row in-process fixture and asserts the real Vizro/BSL board is not mounted **When** this story runs **Then** either Atlas's real board is reachable through the host under the isolation pattern with the same two-users test passing against it, or STEWRD-CAP-115's success criterion is rewritten to name the fixture as the deliverable with a dated ruling — one or the other
**And** the **`secure-live-dashboards` adoption decision rides with it, as one decision, not two** (fleet readiness 2026-09-09, stB-B6 / § 2.3 C15): if the real board is mounted, this story **installs `pyforge.steward.dashboard` in `INSTALLED_APPS`** and routes the board's loads through `audit` + `export` — today the app is in no `INSTALLED_APPS` (`base.py` has zero `dashboard` matches), so `AuditEntry` (`models.py:43`, `migrations/0001_initial.py`) has no table anywhere and six of nine modules (`middleware`, `audit`, `views`, `navigation`, `models`, `export`) have zero consumers; if instead the criterion is rewritten to name the fixture, then `spec-secure-live-dashboards`' **Django half is rewritten as deferred in the same act**
**And** the accuracy correction lands with it: `convergence.md:38,:129`'s "never adopted" becomes **"adopted at fixture grade (`django-atlas/board.py:17-20`, a 5-row in-process fixture); the real Vizro board (`pyforge/atlas/dashboard/app.py`) imports zero steward modules"** — the old wording understates what exists and would send an implementer to build a seam that is already there
