---
title: '83.6: Dispatch resyncs a stale codegraph index before it launches a session'
type: bugfix
ticket: 6
created: '2026-10-02'
status: done
baseline_revision: 'abbb7ba05f5ce65e54b320b4d30e2c9e7d916c90'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Dispatch shells `steward session check` (Story 63.4) and folds a non-ok verdict into the WARN MRS-DISP-049. The codegraph index goes stale every time the primary checkout pulls `main`, so every dispatch after a landing warned `codegraph-index: stale` on 2026-10-02 until `marshal seed kit --apply` resynced it by hand.

**Approach:** When the only non-ok rows are the codegraph index (and the kit row that reports it), prelaunch runs the kit's incremental codegraph resync within the kit's own ceiling and re-checks; a resync that fails or times out leaves today's warning, and nothing here blocks a launch.

Ledger key: `83-6-dispatch-resyncs-a-stale-codegraph-index-before-it-launches-a-session`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- Story 63.4 (`spec-pyforge-steward` STEWRD-CAP-5) and the token-economy kit (Story 28.3). A defect of shipped behaviour, so no new CAP; `spec-feature-flag-governance` Q1: a `fix` needs no flag.

## Acceptance Criteria

- Given the session check reports only codegraph-index stale When prelaunch runs Then it resyncs, re-checks and launches with no MRS-DISP-049
- Given the resync fails or times out When prelaunch runs Then it warns MRS-DISP-049 and launches
- Given another non-ok row When prelaunch runs Then it warns as today
- Given the resync removed When its new test runs Then it fails (mutation)

## Boundaries & Constraints

**Always:** Fix the defect where the shipped behaviour lives, and pin it with a test that fails without the fix.

**Never:** Never block a launch on the resync. Do not resync when the index is fresh.

</intent-contract>

## Binding

Parent: Story 63.4 (`spec-pyforge-steward` STEWRD-CAP-5) and the token-economy kit (Story 28.3).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-02 (night) entry.
Ledger key: `83-6-dispatch-resyncs-a-stale-codegraph-index-before-it-launches-a-session`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-02 at the operator's request to chain the defects found landing Phase 2.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

## Review Triage Log

### 2026-10-03 — Landing review (operator session)
- The first verification failed on the operator's launch environment (`python` not on PATH); the land-only re-dispatch then refused on `lint-types`: mypy `call-arg`, `index_builder(repo_root, stale=True, process=process)` does not match the `IndexBuilder` protocol `(repo_root, *, stale)`. Fixed mechanically: `_resync_stale_codegraph_index` no longer takes or passes `process` (production's `build_codegraph_index` defaults it; the test fakes accept and ignore it). `lint-types`, `pyforge-marshal-test` (10830 passed), `pyforge-deps-test`, `pyforge-core-test`, `deferred-work-check` and `spec_surface_reconcile.py` green.
- Reviewed against the intent contract: resync only when the non-ok rows are exactly `token-kit` + a stale `codegraph-index`, one re-check, never blocks — accepted.

### 2026-10-02 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none — blind/edge/verification-gap/intent layers found no actionable gaps on the diff)

## Auto Run Result

Status: done

**Summary:** Prelaunch now runs the kit's incremental `codegraph sync` when `steward session check` reports only stale `token-kit` / `codegraph-index` rows, re-checks once, and omits MRS-DISP-049 when the second check passes.

**Files changed:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` — resync + re-check path in `_surface_session_precondition_findings`
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py` — AC coverage and mutation test

**Review:** 0 patches; nothing deferred.

**Follow-up review recommended:** false

**Verification:** `pyforge-marshal-test` pass; `pyforge-deps-test` pass; `lint-types` exit 0; `python scripts/spec_surface_reconcile.py` OK after memlog reconcile.

**Residual risk:** Resync triggers only when the codegraph-index detail contains the substring `stale` (matches steward's stale wording); missing-index kit failures still warn without auto-init.

## Criteria from v6 epics.md (Story 83.6)

As the operator dispatching after pulling `main`,
I want dispatch to refresh a stale codegraph index itself instead of only warning,
So that a session never starts against an index older than the tree it edits.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** Story 63.4 (`spec-pyforge-steward` STEWRD-CAP-5, the session check
folded into dispatch); the token-economy kit (Story 28.3, `SPEC-marshal-token-economy` MARSHL-CAP-3/MARSHL-CAP-4) • **Surface:**
`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` (`_surface_session_precondition_findings`), the seed kit's codegraph verb, their unit tests
**Given** the session check reports `codegraph-index: stale` and no other non-ok row
**When** dispatch's prelaunch runs
**Then** it runs the kit's incremental codegraph resync, bounded by the kit's own ceiling, re-checks, and launches with
no MRS-DISP-049
**And** a resync that fails or times out still warns MRS-DISP-049 and never blocks the launch; any other non-ok row
warns as today; removing the resync fails its new test (mutation); `pixi run --frozen -e pyforge-marshal
pyforge-marshal-test` green
