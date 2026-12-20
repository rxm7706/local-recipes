---
title: '67.18: The Unifying Strategy deck states the present'
type: chore
ticket: 18
created: '2026-11-28'
status: done
story: 67-18-the-unifying-strategy-deck-states-the-present
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/pyforge-unifying-strategy/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-18-the-unifying-strategy-deck-states-the-present.md'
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

**Problem:** The Unifying Strategy deck states an earlier tree; among them, its Story deck says A is the copy source and then archived, where A is never archived.

**Approach:** Refresh it with the refresh run and rewrite its prose to the present.

Ledger key: `67-18-the-unifying-strategy-deck-states-the-present`. Type / Effort / Deps: docs / L / S-67.5, S-67.6, S-67.7. Flag: none (`spec-feature-flag-governance` Q1: documentation).

### Living CAP citations

- spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28).
- FR-16.1 ← HERALD-CAP-65.
- FR-16.4 ← HERALD-CAP-66.
- no AD moves.

## Boundaries & Constraints

**Always:**
- Check each claim against the station's `--help`, `contract.md`, skill and Spec on the day.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never publish to claude.ai from the story; the operator publishes.
- Never type a count or date; mark it under the "as of" stamp.
- Never publish to the operator's claude.ai account; publishing is the operator's act (HERALD-CAP-47's rule).

## Acceptance Criteria

**Given** the Unifying Strategy deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, its Story deck says A is the copy source and then archived, where A is never archived
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-unifying-strategy`, `deck-facts pyforge-unifying-strategy --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/deck_currency.py --root . --json` -- expected: exit 0, and no finding names presentations/pyforge-unifying-strategy/
- `pixi run -e pyforge-guild deck-facts pyforge-unifying-strategy --check` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.18. Ledger key `67-18-the-unifying-strategy-deck-states-the-present`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: refreshed; every surface rewritten to the present (poster, deck prototype, Story page, executive summary, three Marp sources, README); facts re-derived, Infographic Deck and exports re-derived; `deck_currency.py` reports no finding for the deck, `deck-facts --check` 0 unmarked / 0 mismatch / 0 drifted, and the deck's strict `xfail` in `test_deck_history.py` XPASSes (the mark is the main session's to remove). The deck has no React engine, so `npm run extract` and `deck-qa` (which needs `dist/`) do not apply; the narration extract does not exist for this deck. Status `in-review`.
- 2026-11-28: review fixes (round 5): the host's import rule now states its one dated carve-out (`src/platform/ingest/github_projects/` imports `pyforge.steward.keys` and `.sync`, allow-listed file by file) on every head, and stations arrive from the workspace's own packages (pixi path dependencies), not published conda packages; the Story page says where stations call each other's code (Doctor and Atlas through Warden's `gate` extra, Scribe's plane store through Atlas) and is static HTML that renders with no script; the retired product name "chrome" is gone ("one interface", "shared interface"); `support.js` and `deck-stage.js` references to files the folder does not ship are removed; README measurements re-taken. Derived Infographic Deck, Marp standalone and pptx await re-derivation (`input-hash`).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.18)

As anyone the deck is shown to,
I want the Unifying Strategy deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; FR-16.4 ← HERALD-CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-unifying-strategy/**`
**Spec:** `planning-artifacts/specs/spec-67-18-the-unifying-strategy-deck-states-the-present.md`
**Given** the Unifying Strategy deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, its Story deck says A is the copy source and then archived, where A is never archived
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-unifying-strategy`, `deck-facts pyforge-unifying-strategy --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1) and `HERALD-REQ-57` (FR-16.4). Restored on the evidence of `archive-v6/epics.md` line 3442, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
