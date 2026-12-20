---
title: A shared-surface diff also clears its own full suite, not just the station's bound gate
type: feature
ticket: 12
created: '2026-09-11'
status: done
updated: '2026-09-11'
baseline_revision: 8365d1f0f5e62fb810f113fa719ad4def5d46c4a
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/specs/spec-marshal-single-story-dispatch/SPEC.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-single-story-dispatch-is-a-marshal-verb-not-a-se/tickets/story-verification-is-the-product-no-landing-on-a-self-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** MARSHL-CAP-161's bound per-station verify command is a floor, not a ceiling. A dispatch whose diff touches the shared Django host (`src/platform/`) can pass its station-bound gate while shipping defects only caught by the platform's full CI test suite — live on steward Story 49.14 rescue (2026-09-10/11).

**Approach:** Reuse the `changed` diff `evaluate_dispatch_verification` already reads for scope. When any changed path is under hardcoded `src/platform/`, run the station-bound commands first (unchanged), then additionally run `pixi run -e local-recipes platform-ci-local -- --test` via the same `ProcessPort` + `classify_outcome` path. Failures emit a new `MRS-GATE-015` finding (GATE_FAILED), distinct from station-bound `MRS-GATE-001`. Pure detection helpers live in `core/gate.py` alongside existing gate classifiers.

## Boundaries & Constraints

**Always:** Station-bound `MRS-GATE-010`/`011` verify commands run first and unchanged. Cross-surface gate keys on diff paths under `src/platform/` only — never on which station dispatched. Shared directory prefix is hardcoded (MARSHL-CAP-170 non-goal against reopening per-station binding).

**Never:** Cross-surface failure downgraded to advisory or silently skipped. Cross-surface check does not replace station-bound gate. Do not make `platform-ci-local` configurable per station.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| STATION_ONLY_DIFF | Changed files only under station package tree | Station verify runs; cross-surface command not invoked; no `MRS-GATE-015` | No error expected |
| PLATFORM_DIFF_PASS | Changed files include `src/platform/...`; platform-ci-local exits 0 | Station verify + cross-surface both run; verification VERIFIED if no other findings | No error expected |
| PLATFORM_DIFF_FAIL | Changed files include `src/platform/...`; station verify green; platform-ci-local exits non-zero | `MRS-GATE-015` GATE_FAILED; verification REFUSED | Named refusal, not landing |
| CROSS_STATION_BAR | Two stories from different stations, both diff `src/platform/` | Identical cross-surface command and finding shape | No station-specific bypass |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py` — `evaluate_dispatch_verification`: after existing station verify + scope + reclassify, invoke cross-surface command when `gate.changed_files_touch_shared_surface(changed)`; record in envelope `data["cross_surface_check"]`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py` — pure helpers: `SHARED_SURFACE_PREFIX`, `changed_files_touch_shared_surface`, `shared_surface_verify_command`, `cross_surface_failure_code` (`MRS-GATE-015`); use existing `classify_outcome` for run results.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py` — register `MRS-GATE-015`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py` — classify `MRS-GATE-015` as `Verdict.GATE_FAILED` (same rung as `MRS-GATE-001`, never WARN).
- `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py` — add `MRS-GATE-015` to expected registry set.
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py` — unit tests for matrix rows via `FakeProcess`/`FakeVcs` (extend `FakeProcess` to recognize platform-ci-local token signature).

## Tasks & Acceptance

**Execution:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py` — add shared-surface prefix detection + command constant + `MRS-GATE-015` code constant — pure helpers for dispatch_verify.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py` — wire additive cross-surface verify after station commands when diff touches `src/platform/` — MARSHL-CAP-170 driver.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py` — register `MRS-GATE-015`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py` — map `MRS-GATE-015` → `GATE_FAILED`.
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_verification.py` — matrix coverage + 49.14-style fixture (bound green, platform red → REFUSED naming `MRS-GATE-015`).
- `src/shared/packages/pyforge-marshal/tests/unit/test_findings.py` — registry membership for `MRS-GATE-015`.

**Acceptance Criteria:**
- Given a diff touching only the dispatch station's package, when verification runs, then behavior matches pre-22.12 (no cross-surface command, no `MRS-GATE-015`).
- Given a diff touching `src/platform/`, when verification runs, then station-bound verify runs first and `platform-ci-local -- --test` additionally runs.
- Given the 49.14 replay (station verify green, platform suite red), when verification runs, then verdict is REFUSED with `MRS-GATE-015`, not VERIFIED.
- Given two dispatches from different stations with platform diffs, when verification runs, then both use the same cross-surface command and finding code.

## Verification

**Commands:**
- `pixi run -e pyforge-marshal pyforge-marshal-test` — expected: all unit tests pass including new cross-surface cases.

## Review Triage Log

### 2026-09-11 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none — self-review after full test suite green)

## Auto Run Result

Status: done
Summary: Story 22.12 (FR-193 MARSHL-CAP-170) adds an additive cross-surface verify gate: when a dispatch diff touches `src/platform/`, `evaluate_dispatch_verification` runs `platform-ci-local -- --test` after the station-bound gate; failures emit `MRS-GATE-015` (GATE_FAILED). Station-only diffs unchanged.
Files:
- `core/gate.py` — shared-surface detection + hardcoded command/constants
- `dispatch_verify.py` — `_run_verify_command` helper + cross-surface wiring
- `core/findings.py`, `core/verdict.py` — register/classify `MRS-GATE-015`
- `core/dispatch_retry.py` — transient retry for cross-surface gate failures
- `tests/unit/test_dispatch_verification.py` — matrix + 49.14 fixture tests
- `tests/unit/test_findings.py` — registry membership
Verification: `pixi run -e pyforge-marshal pyforge-marshal-test` — **7790 passed**, 12 deselected.
Review: 0 patch findings; follow-up review not recommended.

## Criteria from v6 epics.md (Story 22.12)

**Type:** feature • **Effort:** M • **Deps:** S-22.3 • **FR/AD:** FR-193 (spec-marshal-single-story-dispatch, MARSHL-CAP-170; decomposed 2026-09-11 — motivated by a live rescue the same day)
**Surface:** `dispatch_verify.py::evaluate_dispatch_verification` (the MARSHL-CAP-161 driver — reuses
the `changed` diff it already computes via `vcs.changed_files` for the scope check, no new
diff read), `core/gate.py` (new cross-surface check + finding code, alongside
`classify_outcome`/`check_scope_with_mode`), `tests/unit/test_dispatch_verify.py`
**Note:** found live 2026-09-10/11 rescuing steward Story 49.14: it passed MARSHL-CAP-161's bound
`pyforge-steward-test` gate and the harness's own targeted pytest run — whose review pass
explicitly considered and rejected "verification command misses platform tests" as
false — while shipping four real defects (a `ModuleNotFoundError` masking an unresolvable
`twine`/`rich` conflict, a genuine portal client-only boundary violation, a nested
`asyncio.run()` bug, and ruff findings) that surfaced only under a full
`platform-ci-local -- --test` run. GitHub Actions, the intended backstop for exactly this
class of gap, had been down fleet-wide the entire session, so the bound per-station command
was the only gate running. `MRS-GATE-010`/`011`'s fixed, anti-gaming per-station binding is
unchanged and always runs first — this is an additive gate, never a substitute for it, and
never configurable per station (the shared directory is `src/platform/`, hardcoded, matching
the CAP's own non-goal against reopening `MRS-GATE-011`'s binding).
**Given** a dispatched story whose diff (already read for the MARSHL-CAP-161 scope check) touches
only its own station's package **When** verification runs **Then** it lands exactly as
today — the station-bound command runs, no new gate is reached, and `evaluate_dispatch_verification`'s
existing verdict shape is unchanged; **given** a story whose diff touches `src/platform/`
**When** verification runs **Then** the station-bound `MRS-GATE-010`/`011` command runs
first and must pass on its own, and `pixi run -e local-recipes platform-ci-local -- --test`
additionally runs and must pass before MARSHL-CAP-162 land — a failure produces a loud, named
non-landing finding (never a silent skip, never downgraded to advisory) distinct from the
station-bound command's own findings; **given** the 49.14 fixture replayed (bound gate
green, full platform suite red) **When** verification runs **Then** the verdict is a
refusal naming the cross-surface gate, not a landing; and **given** any two stories whose
diffs both touch `src/platform/` **When** dispatched from different stations **Then** both
are held to the identical cross-surface bar — the check keys on the diff surface alone,
never on which station dispatched the story.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-193` (FR-193). Restored: `MARSHL-REQ-193` from `archive-v6/epics.md` line 3733 (Story 22.12's `**FR/AD:**` line: `FR-193`).
