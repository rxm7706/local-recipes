---
title: '67.7: The standard states the present, tests hold it, and the Design-wrapped head retires'
type: chore
ticket: 7
created: '2026-11-28'
status: done
story: 67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/infographic-standard.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/six-act-framework.md'
  - 'src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py'
  - 'src/shared/packages/pyforge-herald/tests/**'
  - 'scripts/deck_trio.py'
  - 'tests/scripts/test_deck_trio.py'
  - 'presentations/pyforge-*/project/* - Infographic.dc.html'
  - '.stamp.json'
  - 'presentations/pyforge-*/README.md'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The standard asks posters for history (a seed, programs shipped, receipts) and a byte floor, nothing refuses a Story id or a dated narrative on a deck, and `deck-trio` still writes a Design-wrapped head.

**Approach:** Write the present-tense rule and content floors into the standard, hold them with a history test over every deck surface and herald docs page, and retire the head.

Ledger key: `67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires`. Type / Effort / Deps: chore / L / S-67.2 (cross-station: marshal Story 132.1, same PR: `_PITCH_CHECK` stops requiring the head). Flag: none (`type: chore`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28), HERALD-CAP-8, HERALD-CAP-14, HERALD-CAP-20 (amended).
- FR-16.1 ← HERALD-CAP-65.
- pyforge-herald:AD-3 (amended).

## Boundaries & Constraints

**Always:**
- Make every `xfail` strict and name its Story.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never exempt anything but the roadmap's progression.
- Never weaken an existing test.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** the standard asks for a seed, programs shipped and a byte floor, no test refuses a Story id or a dated narrative, and `deck-trio` writes a Design-wrapped head nothing needs
**When** the standard takes content floors and the present-tense rule, `tests/unit/test_deck_history.py` checks every station deck surface and herald docs page, and the heads leave the tree
**Then** the tests fail by name on a Story, Epic or pull-request id, an unmarked date in running text, a seed, programs-shipped or receipts section, or a retired capability shown live, with the roadmap exempt
**And** a deck not yet refreshed is a strict `xfail` naming its Story (67.10–67.19), so the mark must leave when the deck is refreshed and none remains at the end

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0
- `pixi run -e pyforge-guild pytest tests/scripts/test_deck_trio.py -q` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.7. Ledger key `67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: implemented (wave 3, lane L1): `tests/unit/test_deck_history.py` holds the ten station decks' surfaces and herald's docs pages with the currency check's `history-marker` and `retired-cap` rules and its own `history-section` rule (seed, programs shipped, receipts), the roadmap exempt; each station deck is a strict `xfail` naming its refresh Story (67.10-67.19), herald's docs pages pass unmarked. `deck-trio --head` and the ten `- Infographic.dc.html` heads with their stamps leave the tree; `deck-facts` walks no head and `sync-all` runs `deck-trio --deck`. The deck READMEs that name the heads are rewritten by their refresh Stories. Status stays `ready-for-dev` until `pyforge-herald-live-test` exits 0 in the integration tree (it needs `pyforge.herald.deck_refresh` in `flags.json` and the docs-site fixes of the parallel lane).
- 2026-11-28: in review (integration after wave 3). With `pyforge.herald.deck_refresh` in the flag tree, `pyforge-herald-live-test` exits 0 in the integration tree (831 passed, the ten station decks' strict xfails holding, then 5 passed), `pyforge-herald-test` exits 0, and `lint-types` exits 0.
- 2026-11-28: adversarial review fixes (review w4, round 1). `test_the_roadmap_is_exempt` plants the roadmap among herald's judged docs pages and consults `EXEMPT` (named without it, clear with it); the currency check's author exemption no longer covers the `history-marker` and `retired-cap` rules this test holds (Story 67.4's fix).
- 2026-11-28: adversarial review fixes (review w4, round 2). `deck-trio` no longer writes `<x-import ... from="./deck-stage.js">` into an Infographic Deck whose folder ships no `deck-stage.js` (nine of the ten station decks): the slides then sit directly in `<x-dc>`, and when the folder has the file it is a stamp input (Story 67.5's `refresh.trio_target`), as `support.js` already was.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.7)

As a reader of any herald output,
I want the present-tense rule written down and held by tests,
So that a deck or page that tells history fails by name instead of waiting for a reader to notice.

**Type:** chore • **Effort:** L • **Deps:** S-67.2 (cross-station: marshal Story 132.1, same PR: `_PITCH_CHECK` stops requiring the head) • **FR/AD:** spec-pyforge-herald HERALD-CAP-65 (minted 2026-11-28), HERALD-CAP-8, HERALD-CAP-14, HERALD-CAP-20 (amended); FR-16.1 ← HERALD-CAP-65; pyforge-herald:AD-3 (amended)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/infographic-standard.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/six-act-framework.md`, `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py`, `src/shared/packages/pyforge-herald/tests/**`, `scripts/deck_trio.py`, `tests/scripts/test_deck_trio.py`, `presentations/pyforge-*/project/* - Infographic.dc.html` and their `.stamp.json`, `presentations/pyforge-*/README.md`
**Spec:** `planning-artifacts/specs/spec-67-7-the-standard-states-the-present-tests-hold-it-and-the-design-wrapped-head-retires.md`
**Given** the standard asks for a seed, programs shipped and a byte floor, no test refuses a Story id or a dated narrative, and `deck-trio` writes a Design-wrapped head nothing needs
**When** the standard takes content floors and the present-tense rule, `tests/unit/test_deck_history.py` checks every station deck surface and herald docs page, and the heads leave the tree
**Then** the tests fail by name on a Story, Epic or pull-request id, an unmarked date in running text, a seed, programs-shipped or receipts section, or a retired capability shown live, with the roadmap exempt
**And** a deck not yet refreshed is a strict `xfail` naming its Story (67.10–67.19), so the mark must leave when the deck is refreshed and none remains at the end
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1) and `HERALD-CAP-14`. Restored on the evidence of `archive-v6/epics.md` line 3266, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65 (minted 2026-11-28), CAP-8, CAP-14, CAP-20 (amended); FR-16.1 ← CAP-65; pyforge-herald:AD-3 (amended)
