---
title: "117.45: Scribe's live half runs on every team-memory edit"
type: bugfix
ticket: 45
created: '2026-11-28'
status: done
difficulty: 'small'
story: 117-45-scribe-s-live-half-runs-on-every-team-memory-edit
spec: spec-pyforge-steward
surface:
  - .github/workflows/pyforge-station-tests.yml
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-45-scribe-s-live-half-runs-on-every-team-memory-edit.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-loads-the-hubs-not-every-record/tickets/story-scribe-capture-files-each-record-s-line-under-a-plan.md
  - src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The `changes` step of `.github/workflows/pyforge-station-tests.yml` fires scribe's live half
(`scribe_live_paths`) for `.claude/memory/MEMORY.md` and `.claude/memory/feedback` only. Since scribe Story 37.3 a
capture writes a record and one line in a hub under `.claude/memory/hubs/` and never `MEMORY.md`, so a project or
reference capture, or a hub-only edit, fires no lane, and scribe's index test (spec-pyforge-scribe:SCRIBE-CAP-36) first runs
on a later PR. Found by the independent review of scribe Epic 37 (2026-11-28).

**Approach:** Replace the two entries with the directory `.claude/memory`. The `on.pull_request.paths` globs already
list `.claude/**`, so no other line moves.

Ledger key: `117-45-scribe-s-live-half-runs-on-every-team-memory-edit`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-175 / FR-49 (realized, no text change): a PR's CI runs the lanes its diff touches.

## Boundaries & Constraints

**Never:** move another job's paths; edit a test to make the trigger map pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — The trigger map holds.**
  `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` exits 0.
- **AC2 — The directory is listed.** `grep -c '^            .claude/memory$' .github/workflows/pyforge-station-tests.yml`
  prints 1, and `grep -c '.claude/memory/feedback' .github/workflows/pyforge-station-tests.yml` prints 0.

## Binding

- Parent capability: `spec-pyforge-steward` STEWRD-CAP-175 / FR-49 (realized, no text change).
- Dream: `docs/dreams/pyforge-steward.md` § Realization log, the 2026-11-28 entry on scribe's live half.
- Epic: Epic 117. Ledger key `117-45-scribe-s-live-half-runs-on-every-team-memory-edit`, minted `in-progress`.

## Spec Change Log

- 2026-11-28: minted from the review of scribe Epic 37, built in the same PR.

## Criteria from v6 epics.md (Story 117.45)

As the owner of the team-memory index test,
I want scribe's live half to run whenever any file under `.claude/memory/` changes,
So that a capture that writes only a record and a hub line is still judged in CI.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); spec-pyforge-scribe:SCRIBE-CAP-36; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a lane that a changed input should fire did not)
**Surface:** `.github/workflows/pyforge-station-tests.yml` (the `changes` step's `scribe_live_paths`), `docs/reference/github-workflows.md` (regenerated if it moves)
**Spec:** `planning-artifacts/specs/spec-117-45-scribe-s-live-half-runs-on-every-team-memory-edit.md`
**Given** scribe's live paths list `.claude/memory/MEMORY.md` and `.claude/memory/feedback`, and since scribe Story 37.3 a capture writes a record and a hub line and never `MEMORY.md`
**When** the two entries become the one directory `.claude/memory`
**Then** a change to any record, hub or `MEMORY.md` fires scribe's live half
**And** no other job's paths move, and `test_station_tests_trigger_map.py` passes
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8556, the archived Story 117.45's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); spec-pyforge-scribe:CAP-36; no AD moves
