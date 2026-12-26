---
title: "40.2: AGENTS.md follows herald's retired Design verbs"
type: chore
ticket: 2
created: '2026-11-28'
status: done
difficulty: 'small'
story: 40-2-agents-md-follows-herald-s-retired-design-verbs
spec: spec-pyforge-scribe
surface:
  - AGENTS.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-sentinel-text-comes-home/tickets/story-agents-md-follows-herald-s-retired-design-verbs-plan.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Herald's entry of 2026-11-28 retires herald's Design connection: the verbs `seed`, `pull`, `push`, `watch` and `status`, the Design legs of `sync-all`, and the `claude-design` MCP bridge. After herald Story 67.3 a session that follows either line is sent to a verb or a bridge that is gone.

**Approach:** The herald entry of the SKF block is the export's text: herald's skill is rebuilt with `skf-update-skill` and exported (herald Epic 67), and the block is refreshed by that export, never by hand (SCRIBE-CAP-27's rule). The Read-on-trigger row is prose outside the markers and is edited here: it drops the `claude-design` MCP and names the rewritten `docs/how-to/presentation-deck.md` and the section herald's rewrite leaves, so that every path and heading the row cites resolves (`governance-currency`). Nothing else in `AGENTS.md` moves; SCRIBE-CAP-27's intent and success do not change (the capability is realized with no text change).

Ledger key: `40-2-agents-md-follows-herald-s-retired-design-verbs`. Type / Effort / Deps: docs / S / cross-station: builds after herald:S-67.3, same PR.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-27 (shipped 2026-11-11): realized, no text change; FR-16.

## Boundaries & Constraints

**Always:** edit `AGENTS.md` outside the `bmad:context` block only for the Read-on-trigger row; let the skill export write the herald SKF entry; reconcile this Spec's surface with a memlog line and a scoped stamp (`AGENTS.md` is on it).

**Never:** hand-edit the SKF managed block; name a heading that herald's rewritten page does not have; change another row or rule of `AGENTS.md`.

</intent-contract>

## Acceptance Criteria

- **AC2 — Every path and heading the row cites resolves.**
  `pixi run -e pyforge-guild governance-currency` exits 0 on `AGENTS.md` and `CLAUDE.md`.
- **AC3 — The instruction surface stays one file.**
  `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py -q` exits 0.

## Verification

**Commands:**
- `! grep -q 'claude-design' AGENTS.md` -- expected: exit 0 (the MCP name is gone from `AGENTS.md`).
- `pixi run -e pyforge-guild governance-currency` -- expected: exit 0 on `AGENTS.md` and `CLAUDE.md`.
- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py src/shared/packages/pyforge-scribe/tests/meta/test_cutover_wording.py -q` -- expected: exit 0.
- `pixi run -e pyforge-guild spec-surface-check` -- expected: exit 0 after the memlog's Surface reconcile line naming `AGENTS.md` and a scoped `--write-baseline --spec pyforge-scribe/spec-pyforge-scribe` stamp from a clean, `git add`ed tree.

## Binding

- Parent capability: `spec-pyforge-scribe` SCRIBE-CAP-27 (realized, no text change); FR-16.
- Epic: Epic 40. Ledger key `40-2-agents-md-follows-herald-s-retired-design-verbs`, minted `backlog`.
- Deps: herald Story 67.3 (the verbs retire), same PR; builds last.

## Spec Change Log

- 2026-11-28: minted with Epic 40.
- 2026-11-28: implemented (wave 3). `skf-export-skill` exported pyforge-herald 0.1.5 and pyforge-steward 0.1.4, which rewrote the SKF block's herald and steward entries (no hand edit inside the markers). AC1, AC2 (`governance-currency` exit 0) and AC3 (61 passed) hold.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria (Story 40.2)

As an agent reading `AGENTS.md`,
I want its herald skill line and its Read-on-trigger row for decks to name only what herald keeps,
So that no session is sent to a `claude-design` MCP bridge or a Design verb that no longer exists.

