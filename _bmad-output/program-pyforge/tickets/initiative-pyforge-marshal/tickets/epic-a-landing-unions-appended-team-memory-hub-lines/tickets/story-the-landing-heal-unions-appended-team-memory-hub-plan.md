---
title: '128.1: The landing heal unions appended team-memory hub lines'
type: bugfix
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 128-1-the-landing-heal-unions-appended-team-memory-hub-lines
spec: spec-pyforge-marshal
surface:
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_heal.py
  - src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-128-1-the-landing-heal-unions-appended-team-memory-hub-lines.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-phase-2-landing-defects-dispatch-liveness-whole/tickets/story-the-landing-heal-unions-appended-team-memory-ind-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-session-loads-the-hubs-not-every-record/tickets/story-scribe-capture-files-each-record-s-line-under-a-plan.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Scribe Story 37.3 makes `scribe capture` append each record's line to a hub file under
`.claude/memory/hubs/` instead of `.claude/memory/MEMORY.md`. The landing heal treats `MEMORY.md` as a mechanical
conflict path (Story 83.11) and no hub file, so two landings that each capture under the same hub would be refused
(MRS-DISP-038) and fixed by hand.

**Approach:** A hub file is an index of the same shape as `MEMORY.md`: a preamble and `## ` sections whose bodies
captures only append to. `is_team_memory_index_path` answers true for `.claude/memory/MEMORY.md` and for
`.claude/memory/hubs/<name>.md` (one level, `.md` only), and the heal resolves either with
`union_team_memory_index_texts`, unchanged: base lines byte-for-byte, then main's appended lines, then the branch's
not already present; an edit, a removal or a reordering returns `None` and escalates.

Ledger key: `128-1-the-landing-heal-unions-appended-team-memory-hub-lines`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-283 (realized, no text change): a landing unions append-only files instead of refusing.

## Boundaries & Constraints

**Never:** do not widen the predicate past `.claude/memory/hubs/*.md`; do not change the union rule.

</intent-contract>

## Acceptance Criteria

- **AC1 — A hub conflict of appends unions; anything else escalates.**
  `pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py -q` exits 0, with cases for: two appends to one hub resolved base, main, branch; an edited hub line returning `None`; `.claude/memory/hubs/sub/x.md`, `.claude/memory/hubs/x.txt` and `.claude/memory/feedback/x.md` not mechanical.
- **AC2 — Marshal's suites pass.** `pixi run -e pyforge-marshal pyforge-marshal-test` and
  `pixi run -e pyforge-marshal pyforge-marshal-live-test` exit 0.
- **AC3 — Lint and types.** `pixi run --frozen -e pyforge-guild lint-types` exits 0.

## Binding

- Parent capability: `spec-pyforge-marshal` MARSHL-CAP-283 (realized, no text change).
- Dream: `docs/dreams/pyforge-marshal.md` § Realization log, the 2026-11-28 entry.
- Epic: Epic 128. Ledger key `128-1-the-landing-heal-unions-appended-team-memory-hub-lines`, minted `in-progress`.
- Deps: none; it lands with scribe Epic 37 in one PR.

## Spec Change Log

- 2026-11-28: minted with Epic 128.

## Review findings (round 1, 2026-11-28)

- None against this story: the predicate and the union were read clean. The review's m1 (scribe capture dropped blank lines inside `## Entries`, which would have made a grouped hub's capture a rewrite this heal escalates) is fixed in scribe Story 37.3.

## Criteria from v6 epics.md (Story 128.1)

As the operator whose landings capture team memory,
I want the landing heal to union two landings' appended lines in the same hub file,
So that a hub conflict is not refused and fixed by hand, as `MEMORY.md` conflicts were before Story 83.11.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** MARSHL-CAP-283 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a capture-only conflict the heal already resolves for `MEMORY.md`)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py`, `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_heal.py`, `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_land_heal.py`
**Spec:** `planning-artifacts/specs/spec-128-1-the-landing-heal-unions-appended-team-memory-hub-lines.md`
**Given** a hub file under `.claude/memory/hubs/` to which main and a landing branch each appended an entry line
**When** the landing heal meets the conflict
**Then** the hub resolves to the base lines, then main's appended lines, then the branch's, as `MEMORY.md` does
**And** a hub that either side edited, removed from or reordered still escalates, and a path outside `.claude/memory/hubs/*.md` is not made mechanical
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-283`. Restored: `MARSHL-CAP-283` from `archive-v6/epics.md` line 12209 (Story 128.1's `**FR/AD:**` line: `CAP-283 (a bare CAP-283 in an Epic whose Requirements declare MARSHL-CAP-283)`).
