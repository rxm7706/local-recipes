---
title: 'Finalize escalations self-clear past a later success'
type: bugfix
ticket: 25
created: '2026-09-10'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `gather_fleet_finalize_escalations` (`cli/dispatch.py:531`) walks a station's dispatch run directories newest-to-oldest and reports the *first* run whose finalize attempt failed, `continue`-ing past any newer run that finalized cleanly rather than stopping at the newest run outright. Once a station has a failed-finalize run anywhere in its history, `marshal status`/`fleet-picture` report it as an active `awaiting-operator` escalation forever, even after later stories dispatch and land successfully and the named worktree has been deleted. Live incident (2026-09-10): pyforge-marshal's Story 33.2 dispatch failed to finalize; the operator recovered it manually (push + PR, outside the supervisor's own finalize/land path) and the worktree was later removed, but `marshal status --project pyforge-marshal` kept reporting `supervisor finalize failed: ... .worktrees/dispatch-pyforge-marshal-33.2` after Stories 33.8/33.9/33.10 all dispatched and landed cleanly on top.

**Approach:** Stop the walk at the newest dispatch run for the station and report an escalation only if *that* run's finalize attempt failed — do not search further back once a newer run has superseded it. Additionally, treat an escalation whose `worktree_path` no longer exists on disk as resolved rather than active, so a manually-recovered-and-cleaned-up worktree cannot resurface even within the newest-run's own history.

## Boundaries & Constraints

**Always:** Preserve the existing behavior when the newest dispatch run for a station *is* the one that failed to finalize (still reports `awaiting-operator` naming that worktree). Keep `FinalizeEscalation`'s existing shape (`story`, `worktree_path`) and its consumers in `cli/status.py` unchanged.

**Never:** Rewrite or delete historical journal files to "fix" old records — the journal is the audit trail. Add a new CLI verb whose sole purpose is manually clearing an escalation (a self-clearing read is the fix, not an acknowledge command). Change `finalize_attempt_failed`'s per-run detection logic — only the walk's stop condition and worktree-existence check.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| NEWEST_RUN_FAILED | Station's newest dispatch run for its story failed to finalize | Escalation reported, naming that run's worktree | Unchanged from today |
| SUPERSEDED_BY_SUCCESS | Newest dispatch run finalized cleanly; an older run (any story) failed to finalize | No escalation reported for the station | The older failure stays in the journal, just not surfaced |
| WORKTREE_ALREADY_GONE | Newest run failed to finalize, but its `worktree_path` no longer exists on disk | No escalation reported (treated as resolved) | Directory-existence check only; no journal mutation |
| NO_RUNS_YET | Station has no dispatch run directories | No escalation reported | Same as today (empty dict entry) |

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:531-559` — `gather_fleet_finalize_escalations`: change the walk to stop at the newest run per slug, and add a worktree-existence guard before recording an escalation
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch*.py` — add coverage for the superseded-by-success and worktree-gone cases (existing tests for the newest-run-failed case should already cover the unchanged path)

## Tasks & Acceptance

**Execution:**
- `cli/dispatch.py` — `gather_fleet_finalize_escalations`: examine only the newest `run_dir` per slug (drop the `continue`-past-non-failures backward search); skip recording when `Path(worktree).is_dir()` is false — fix
- test file (existing `test_dispatch*.py` covering this function, or a new sibling) — add `SUPERSEDED_BY_SUCCESS` and `WORKTREE_ALREADY_GONE` cases from the I/O matrix — test

**Acceptance Criteria:**
- Given a station whose newest dispatch run finalized cleanly but an older run for a different story failed to finalize, when `marshal status --project <slug>` runs, then no `awaiting_operator_remedy`/`finalize_escalation_worktree` is reported for that station
- Given a station whose newest dispatch run failed to finalize and its worktree still exists, when `marshal status` runs, then the escalation is still reported exactly as today
- Given a station whose newest dispatch run failed to finalize but its worktree has since been deleted, when `marshal status` runs, then no escalation is reported
- Given the live pyforge-marshal project post-fix, when `marshal status --project pyforge-marshal --format json` runs, then the stale 33.2 `awaiting-operator` row is gone

## Spec Change Log

## Review Triage Log

## Auto Run Result

Status: done

**Summary:** `gather_fleet_finalize_escalations` now examines only the newest dispatch run per station (via the existing `latest_dispatch_run_dir` helper) instead of walking arbitrarily far back through history for any past failure, and skips recording an escalation whose worktree path no longer exists on disk.

**Files changed:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` — `gather_fleet_finalize_escalations` rewritten to the newest-run-only + worktree-existence-checked contract
- `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_finalize.py` — added `test_gather_fleet_finalize_escalations_superseded_by_success` and `test_gather_fleet_finalize_escalations_worktree_already_gone`
- `spec-28-25-…md` — story contract
- `sprint-status-ledger.yaml` — 28-25 → done

**Review:** Implementation verified directly against the spec's own I/O matrix; no separate review-loop pass run for this single-file fix.

**Verification:** `pyforge-marshal-test` → 7683 passed, 12 deselected (was 7681 passed + 2 pre-existing unrelated failures before this branch also picked up the separate `resolve_max_parallel` test fix — see commit). Live check: `marshal status --project pyforge-marshal --format json` no longer names the stale 33.2 worktree.

**Residual risks:** None identified — the fix only narrows an over-broad history search and adds an existence check; no new escalation states introduced.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test -- -k "finalize_escalation or gather_fleet_finalize"` — expected: all pass, including the two new matrix cases
- `pixi run -e pyforge-marshal marshal status --project pyforge-marshal --format json` — expected: no `33.2` reference anywhere in the output

## Criteria from v6 epics.md (Story 28.25)

As a marshal operator,
I want a station's finalize-escalation report to reflect its newest dispatch run, not any past failure buried in history,
So that fleet status stops naming a worktree that is already gone and work that already landed.

**Type:** fix • **Effort:** S • **Deps:** 28.24 • **FR/AD:** spec-marshal-drain-self-resolution CAP-7 (incident 2026-09-10: pyforge-marshal/33.2)
**Given** a station whose most recent dispatch run for one story failed to finalize, and a later dispatch run for a different story on the same station has since completed **When** `gather_fleet_finalize_escalations` (`cli/dispatch.py`) walks that station's run history **Then** it reports no escalation for the station once a newer run supersedes the failed one, instead of walking arbitrarily far back past successful runs to the oldest matching failure
**And** an escalation naming a worktree path that no longer exists on disk is treated as resolved, not active
**And** `marshal status`/`fleet-picture`'s `awaiting-operator` row clears accordingly, with no change to the case where the newest run is itself the one still stuck
**Status:** done
