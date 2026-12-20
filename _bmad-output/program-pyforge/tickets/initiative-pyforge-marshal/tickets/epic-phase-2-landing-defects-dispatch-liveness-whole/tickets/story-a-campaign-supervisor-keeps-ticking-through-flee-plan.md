---
title: '83.5: A campaign supervisor keeps ticking through fleet-lock contention'
type: bugfix
ticket: 5
created: '2026-10-02'
status: done
baseline_revision: 'e32c50a30f0afc2bf42e6aa37e8f0f177bb84c0f'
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

**Problem:** `cli/dispatch.py::run_fleet_drain` refuses a cycle that cannot take the fleet cycle lock (MRS-DRAIN-010) and returns an envelope with no `data.complete`; `dispatch_fleet_supervisor.cycle_completion` reads that as unreadable, and after `_MAX_CONSECUTIVE_UNREADABLE_CYCLES` (5) the supervisor stops. On 2026-10-02 the marshal campaign stopped this way while a steward campaign held the lock, although the refusal's comment says the detached supervisor simply ticks again.

**Approach:** The MRS-DRAIN-010 refusal carries `data.complete: false`, so the supervisor reads it as an ordinary not-complete cycle and ticks again; the unreadable ceiling keeps counting cycles that truly cannot run.

Ledger key: `83-5-a-campaign-supervisor-keeps-ticking-through-fleet-lock-contention`.
Type / Effort / Deps: fix / S / —.

### Living CAP citations

- Story 22.7 (fleet drain) and Story 22.11 (the campaign supervisor). A defect of shipped behaviour, so no new CAP; `spec-feature-flag-governance` Q1: a `fix` needs no flag.

## Acceptance Criteria

- Given a cycle refused with MRS-DRAIN-010 When the supervisor reads it Then it reads as not complete, not unreadable, and ticks again
- Given five or more contended cycles in a row When the supervisor runs Then it does not stop
- Given a cycle that cannot run at all When it repeats Then it still counts toward the unreadable ceiling
- Given complete dropped from the refusal When its new test runs Then it fails (mutation)

## Boundaries & Constraints

**Always:** Fix the defect where the shipped behaviour lives, and pin it with a test that fails without the fix.

**Never:** Do not retry a cycle inside one tick. Do not raise the unreadable ceiling.

</intent-contract>

## Binding

Parent: Story 22.7 (fleet drain) and Story 22.11 (the campaign supervisor).
Dream: `docs/dreams/pyforge-marshal.md` § *Realization log*, the 2026-10-02 (night) entry.
Ledger key: `83-5-a-campaign-supervisor-keeps-ticking-through-fleet-lock-contention`.
Ledger status at mint: `backlog`.
Deps: —.
Minted 2026-10-02 at the operator's request to chain the defects found landing Phase 2.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-guild lint-types` — expected: exit 0.

## Review Triage Log

### 2026-10-03 — Landing (operator session)
- The session passed dispatch verification; the landing refused MRS-DISP-038 on `.claude/memory/MEMORY.md` (two sessions' team-memory index lines at one spot; Story 83.11 makes the heal merge them). Merged `origin/main` by hand: `MEMORY.md` keeps both index lines, the memlog is the union of both sides.
- Reviewed against the intent: the MRS-DRAIN-010 lock-contention refusal now sets `data["complete"] = False`, so the campaign supervisor reads a not-complete cycle and ticks again instead of counting an unreadable one; pinned in `tests/unit/test_dispatch_fleet.py`. Accepted.
- Green on the merge: `lint-types`, `pyforge-marshal-test` (10877 passed), `pyforge-deps-test`, `pyforge-core-test`, `deferred-work-check`, `spec_surface_reconcile.py`.

### 2026-10-03 — Review pass
- verdicts: 0 findings — high 0, medium 0, low 0, false 0, maybe-false 0
- findings: (none — blind-hunter, edge-case-hunter, verification-gap, and intent-alignment layers reported no actionable gaps against the diff)

### 2026-10-03 — Reset by the operator session
- Run `pyforge-marshal-20261003T020120169Z-d937e761` halted before any work: bmad-build-auto does not recognize the minted status `backlog` (step-01: "status missing or unrecognized"), so it set `blocked`. Status reset to `ready-for-dev`; nothing else changed. The seam defect is chained as Story 83.8.

## Auto Run Result

Status: done

### Summary
MRS-DRAIN-010 fleet-cycle lock refusals now emit `data.complete: false`, so `cycle_completion` treats contended ticks as ordinary not-complete cycles instead of unreadable envelopes that trip the supervisor’s five-cycle stop.

### Files changed
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` — set `data["complete"] = False` on lock refusal before emit.
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py` — assert JSON envelope on MRS-DRAIN-010; supervisor integration test for eight contended ticks.

### Review
- Patches applied: 0
- Deferred: 0
- Rejected: none

### Follow-up review recommendation
`followup_review_recommended: false` (no patch findings this pass).

### Verification
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — pass (10827 passed)
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — pass (130 passed)
- `pixi run --frozen -e pyforge-guild lint-types` — exit 0
- `python scripts/spec_surface_reconcile.py` — exit 0 after memlog reconcile

### Residual risks
None identified; unreadable-cycle behavior for truly broken commands remains covered by existing supervisor tests.

## Criteria from v6 epics.md (Story 83.5)

As the operator running two campaigns at once,
I want a cycle refused for fleet-lock contention read as an ordinary not-complete cycle,
So that a campaign does not stop after five contended ticks.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** Story 22.7 (fleet drain); Story 22.11 (the campaign
supervisor) • **Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` (`run_fleet_drain`'s MRS-DRAIN-010 refusal),
`src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_fleet_supervisor/__main__.py` (`cycle_completion`), their unit tests
**Given** a campaign supervisor whose cycles keep meeting MRS-DRAIN-010 because another campaign holds the fleet cycle
lock
**When** it reads each cycle's envelope
**Then** each reads as not complete (`data.complete` false), not unreadable, and the supervisor ticks again until the
lock frees
**And** a cycle that truly cannot run still counts toward the unreadable ceiling; dropping `complete` from the refusal
fails its new test (mutation); `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green
