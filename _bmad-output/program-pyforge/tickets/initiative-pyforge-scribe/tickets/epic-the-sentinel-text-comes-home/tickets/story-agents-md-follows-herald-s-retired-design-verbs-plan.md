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
  - _bmad-output/projects/pyforge-scribe/planning-artifacts/specs/spec-40-2-agents-md-follows-herald-s-retired-design-verbs.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Herald's entry of 2026-11-28 retires herald's Design connection: the verbs `seed`, `pull`, `push`, `watch` and `status`, the Design legs of `sync-all`, and the `claude-design` MCP bridge. Two lines of `AGENTS.md` name them: the herald entry of the SKF managed block (its `api:` verbs, and the gotcha "seed writes to Claude Design, pull leaves files uncommitted unless --commit") and the Read-on-trigger row for "Decks and prototypes, or a session with the `claude-design` MCP server connected", whose target is § *The MCP bridge* of `docs/how-to/presentation-deck.md`. After herald Story 67.3 a session that follows either line is sent to a verb or a bridge that is gone.

**Approach:** The herald entry of the SKF block is the export's text: herald's skill is rebuilt with `skf-update-skill` and exported (herald Epic 67), and the block is refreshed by that export, never by hand (SCRIBE-CAP-27's rule). The Read-on-trigger row is prose outside the markers and is edited here: it drops the `claude-design` MCP and names the rewritten `docs/how-to/presentation-deck.md` and the section herald's rewrite leaves, so that every path and heading the row cites resolves (`governance-currency`). Nothing else in `AGENTS.md` moves; SCRIBE-CAP-27's intent and success do not change (the capability is realized with no text change).

Ledger key: `40-2-agents-md-follows-herald-s-retired-design-verbs`. Type / Effort / Deps: docs / S / cross-station: builds after herald:S-67.3, same PR.

### Living CAP citations

- `spec-pyforge-scribe` SCRIBE-CAP-27 (shipped 2026-11-11): realized, no text change; FR-16.

## Boundaries & Constraints

**Always:** edit `AGENTS.md` outside the `bmad:context` block only for the Read-on-trigger row; let the skill export write the herald SKF entry; reconcile this Spec's surface with a memlog line and a scoped stamp (`AGENTS.md` is on it).

**Never:** hand-edit the SKF managed block; name a heading that herald's rewritten page does not have; change another row or rule of `AGENTS.md`.

</intent-contract>

## Acceptance Criteria

- **AC1 — No line sends a session to a retired verb or bridge.**
  `! grep -q 'claude-design' AGENTS.md` exits 0, and the herald entry of the SKF block names none of `seed`, `pull`, `push`, `watch`, `status` as a Design verb and says nothing about writing to or pulling from Claude Design.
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
- Dream: `docs/dreams/pyforge-scribe.md`, the 2026-11-28 entry *The Sentinel text comes home before Claude Design closes*, and herald's entry of the same date.
- Epic: Epic 40. Ledger key `40-2-agents-md-follows-herald-s-retired-design-verbs`, minted `backlog`.
- Deps: herald Story 67.3 (the verbs retire), same PR; builds last.

## Spec Change Log

- 2026-11-28: minted with Epic 40.
- 2026-11-28: implemented (wave 3). `skf-export-skill` exported pyforge-herald 0.1.5 and pyforge-steward 0.1.4, which rewrote the SKF block's herald and steward entries (no hand edit inside the markers). The Read-on-trigger row now reads "Decks and infographics — repo-first: author and check them under `presentations/<slug>/`; no Claude Design round trip remains, and publishing one as an artifact is the operator's act" and cites `docs/how-to/presentation-deck.md` without a section: herald Story 67.9 rewrites that page in this PR and its surviving heading is not settled, so the row names the page alone (it resolves either way). AC1, AC2 (`governance-currency` exit 0) and AC3 (61 passed) hold.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 40.2)

As an agent reading `AGENTS.md`,
I want its herald skill line and its Read-on-trigger row for decks to name only what herald keeps,
So that no session is sent to a `claude-design` MCP bridge or a Design verb that no longer exists.

**Type:** docs • **Effort:** S • **Deps:** — (cross-station: builds after herald:S-67.3, which retires the Design verbs, in the same PR) • **FR/AD:** spec-pyforge-scribe SCRIBE-CAP-27 (realized, no text change); FR-16; no AD moves
**Flag:** none (`type: docs`, `spec-feature-flag-governance` Q1)
**Surface:** `AGENTS.md`
**Spec:** `planning-artifacts/specs/spec-40-2-agents-md-follows-herald-s-retired-design-verbs.md`
**Given** `AGENTS.md`'s herald entry in the SKF block lists the verbs `seed`, `pull`, `push`, `watch` and `status` and says "seed writes to Claude Design, pull leaves files uncommitted unless --commit", and its Read-on-trigger row for decks and prototypes sends a session to the `claude-design` MCP server and to § *The MCP bridge* of `docs/how-to/presentation-deck.md`
**When** herald Story 67.3 retires those verbs and herald's skill is rebuilt with `skf-update-skill` and exported
**Then** the herald entry of the SKF block is the export's text for the rebuilt skill (the verbs herald keeps, no Design write or pull), never a hand edit, and the Read-on-trigger row names no `claude-design` MCP and no section that no longer exists
**And** `test_instruction_surface_parity.py` and `test_cutover_wording.py` exit 0 and `governance-currency` exits 0 on `AGENTS.md`
**Status:** done
