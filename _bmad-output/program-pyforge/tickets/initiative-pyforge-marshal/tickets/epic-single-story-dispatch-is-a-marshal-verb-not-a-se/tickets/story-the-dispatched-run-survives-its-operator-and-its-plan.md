---
title: The dispatched run survives its operator, and its journal carries the timing signal
type: feature
ticket: 6
created: '2026-08-23'
status: done
updated: '2026-08-23'
context: []
warnings: []
baseline_revision: e76e1818de6
---

<intent-contract>

## Intent

**Problem:** Dispatched runs die with the operator terminal — no attach/resume, no unsupervised reconciliation, no timing signal for Epic 23 (FR-193 MARSHL-CAP-164).

**Approach:** Killing the dispatching terminal leaves the session running; `marshal status` reports from journal + process facts; attach/resume recovers supervision; story completed while unsupervised reconciles from git facts; failed/abandoned worktree + diff survive (`changes.patch` analog); journal records per-story start/end and baseline→final revisions. Deps: 22.1 done. Completes Epic 22 dispatch slice.

## Acceptance Criteria

- Terminal kill does not stop dispatched session; status from journal + process facts alone.
- Attach/resume recovers supervision of live dispatch.
- Unsupervised completion reconciled from git facts (not lost).
- Abandoned session worktree and diff preserved for recovery.
- Journal carries per-story timing + baseline→final revision fields (Epic 23 effort signal source).
- Epic 22 MARSHL-CAP-159..MARSHL-CAP-164 dispatch path complete after this story.

## Boundaries & Constraints

**Never:** Busy-wait in foreground attach path. Finalize marshal ledger only.

</intent-contract>

## Code Map

- Parent: `spec-marshal-single-story-dispatch/SPEC.md` (MARSHL-CAP-164)
- Journal + attach/resume (AD-22/AD-25/AD-30); Epic 1 work-preservation discipline
- `cli/dispatch.py`, `dispatch_supervisor`, `core/status.py`
- Tests: terminal-survival, attach/resume, unsupervised reconcile, journal timing fields

## Verification

- `pixi run -e pyforge-marshal pyforge-marshal-test` green

## Auto Run Result

Status: done
PR: https://github.com/rxm7706/local-recipes/pull/706
Merge: b38604e61d48e54a8eb9111b16e328d166566a7d
Merge policy: admin merge (`gh pr merge 706 --merge --admin --repo rxm7706/local-recipes`) — GitHub Actions billing blocks CI; local tests green before merge.
Summary: Story 22.6 (FR-193 MARSHL-CAP-164) adds `marshal factory dispatch-attach` / `dispatch-resume` to re-spawn dead completion supervisors, journals per-story timing (`dispatch-timing` with baseline→final revisions for Epic 23), preserves failed dispatch work under `failed/<story>/changes.patch`, and extends `marshal status` with supervision/timing/preserve fields from journal + process facts alone. Completes Epic 22 dispatch slice (MARSHL-CAP-159..MARSHL-CAP-164).
Files:
- `core/dispatch_preserve.py`, `core/dispatch_survival.py` — preserve paths + timing/supervision pure helpers
- `cli/dispatch.py`, `cli/spin.py` — dispatch-attach/resume verbs, supervisor re-spawn
- `dispatch_supervisor/__main__.py` — timing + preserve journaling on completion
- `cli/status.py`, `core/status.py`, `ports/vcs.py`, `adapters/vcs_git.py` — status overlay + worktree patch capture
- `core/findings.py`, `core/verdict.py` — MRS-DISP-023..026
- `tests/unit/test_dispatch_survival.py` — attach/resume, timing, preserve, reconcile fixtures
Verification: `pixi run -e pyforge-marshal pyforge-marshal-test` — **6219 passed**, 12 deselected.
Finalize: chore commit on main after merge (ledger key `22-6-the-dispatched-run-survives-its-operator-and-its-journal-carries-the-timing-signal` → done).

## Criteria from v6 epics.md (Story 22.6)

**Type:** feature • **Effort:** M • **Deps:** S-22.1 • **FR/AD:** FR-193 (spec-marshal-single-story-dispatch, MARSHL-CAP-164)
**Surface:** journal + attach/resume (AD-22/AD-25/AD-30 precedents), Epic 1's work-preservation discipline
**Given** a dispatched run **Then** killing the terminal that issued it leaves the session
running; a fresh `marshal status` reports it from journal + process facts alone;
attach/resume recovers supervision; a story completed while unsupervised is reconciled from
git facts rather than lost; a failed or abandoned session's worktree and diff survive for
recovery (the `changes.patch` analog); and the journal records per-story start/end and
baseline→final revisions — making dispatch the at-source producer of the effort signal
Epic 23 renders (E23 consumes; neither depends on the other landing first).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-164` and `MARSHL-REQ-193` (FR-193). Restored: `MARSHL-CAP-164` from `archive-v6/epics.md` line 3618 (Story 22.6's `**FR/AD:**` line: `spec-marshal-single-story-dispatch, CAP-6`); `MARSHL-REQ-193` from `archive-v6/epics.md` line 3618 (Story 22.6's `**FR/AD:**` line: `FR-193`).
