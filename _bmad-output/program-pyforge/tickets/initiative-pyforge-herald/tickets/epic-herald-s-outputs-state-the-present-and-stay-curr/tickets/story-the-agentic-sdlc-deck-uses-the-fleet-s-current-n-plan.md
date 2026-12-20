---
title: '67.20: The agentic-sdlc deck uses the fleet''s current names'
type: chore
ticket: 20
created: '2026-11-28'
status: done
story: 67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/agentic-sdlc/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/facts-ledger.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The worked-example deck uses names the fleet has since changed.

**Approach:** Apply the current names, as `UPDATE-PLAN.md` lists them, and nothing else.

Ledger key: `67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names`. Type / Effort / Deps: docs / M / S-67.1, S-67.4. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28).
- FR-16.1 ← HERALD-CAP-65.
- no AD moves.

## Boundaries & Constraints

**Always:**
- Change names only.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never rewrite the worked example's narrative.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** the agentic-sdlc worked example names stations, verbs and flags by older names, which its `UPDATE-PLAN.md` lists
**When** a vocabulary pass applies the fleet's current names
**Then** `deck-currency` reports no dead command, flag or station name in the deck
**And** its narrative and slide count are unchanged

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/deck_currency.py --root . --json` -- expected: exit 0, and no finding names presentations/agentic-sdlc/

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.20. Ledger key `67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: vocabulary pass applied to `presentations/agentic-sdlc/` (names only; the narrative and the section count are unchanged); `deck-currency` reads `current` for the deck. In review.
- 2026-11-28: review fixes (round 5, names only): the per-story loop reads Plan → Build (`bmad-build`) → Code review → Retrospective instead of the retired create-story / dev-story workflows; the small-work track is Build with one spec (`bmad-build`) instead of Quick Flow and a tech-spec; `bmad-help` recommends the next skill instead of picking a track; slides re-extracted. Left by the vocabulary-only ruling: the `Quick flow` slide label (its fragment id and deep link), `support.js`, the remote banners. Derived Marp standalone and pptx await re-derivation (`input-hash`).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.20)

As a reader of the worked-example deck,
I want its station, verb and flag names to be today's,
So that the worked example never teaches a name the fleet no longer uses.

**Type:** docs • **Effort:** M • **Deps:** S-67.1, S-67.4 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/agentic-sdlc/**`
**Spec:** `planning-artifacts/specs/spec-67-20-the-agentic-sdlc-deck-uses-the-fleet-s-current-names.md`
**Given** the agentic-sdlc worked example names stations, verbs and flags by older names, which its `UPDATE-PLAN.md` lists
**When** a vocabulary pass applies the fleet's current names
**Then** `deck-currency` reports no dead command, flag or station name in the deck
**And** its narrative and slide count are unchanged
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1). Restored on the evidence of `archive-v6/epics.md` line 3474, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65 (minted 2026-11-28); FR-16.1 ← CAP-65; no AD moves
