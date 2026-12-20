---
title: '67.10: The Atlas deck states the present'
type: chore
ticket: 10
created: '2026-11-28'
status: done
story: 67-10-the-atlas-deck-states-the-present
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/pyforge-atlas/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-10-the-atlas-deck-states-the-present.md'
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

**Problem:** The Atlas deck states an earlier tree.

**Approach:** Refresh it with the refresh run and rewrite its prose to the present.

Ledger key: `67-10-the-atlas-deck-states-the-present`. Type / Effort / Deps: docs / L / S-67.5, S-67.6, S-67.7. Flag: none (`spec-feature-flag-governance` Q1: documentation).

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

**Given** the Atlas deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-atlas`, `deck-facts pyforge-atlas --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/deck_currency.py --root . --json` -- expected: exit 0, and no finding names presentations/pyforge-atlas/
- `pixi run -e pyforge-guild deck-facts pyforge-atlas --check` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.10. Ledger key `67-10-the-atlas-deck-states-the-present`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: refresh run done; status in-review. deck-currency reads `current` with 0 findings for the deck, `deck-facts pyforge-atlas --check` 0 unmarked / 0 mismatch / 0 drifted, and the deck's `test_deck_history.py` case XPASSes (its strict xfail mark is the main session's to remove; until then `pyforge-herald-live-test` reds on that XPASS alone).
- 2026-11-28: review fixes. The ready-capability gloss names spec-pyforge-atlas:ATLAS-CAP-43 (built, its one recorded run open) and spec-pyforge-atlas:ATLAS-CAP-68 (not built) instead of "built, with an attended half still open"; Now / Next match `docs/reference/roadmap.md` (the kill switches of Epic 42 are Now; the recorded run, the estate-source producer and the NFR citations are Blocked, not Next) on the poster, the deck prototype, the Marp deck, infographic and both narrations; the warden edge reads "the one station-to-station code edge" (atlas imports pyforge-core like every station); the README measurement row reads the measured 20,529 px. `deck-facts --check` 0 unmarked / 0 mismatch / 0 drifted; `deck-currency` shows only `input-hash` findings on the derived files, re-derived by the integrating session.
- 2026-11-28: review fixes (verify round 2): the code edges are stated as the tree has them — Atlas imports Warden through its `[gate]` extra (`pyforge-atlas` `pipelines/universal_sbom/gate.py`) and Scribe's graph store imports Atlas's DuckDB writer (`pyforge-scribe` `graph_store_plane.py`); "the one station-to-station code edge" is gone from the poster, the prototype (slides re-extracted, 24 fragments, only slide 21 changed), the Marp deck and the narration. The prototype and the Executive Summary are static HTML with no runtime and render offline; `project/support.js` is removed (nothing in the folder loads it; `deck_trio` writes the tag only when the folder ships the file). README measurement re-taken (20,608 px). Derived Infographic Deck, Marp standalone and pptx re-derive in the integrating session (`input-hash`).
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.10)

As anyone the deck is shown to,
I want the Atlas deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; FR-16.4 ← HERALD-CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-atlas/**`
**Spec:** `planning-artifacts/specs/spec-67-10-the-atlas-deck-states-the-present.md`
**Given** the Atlas deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-atlas`, `deck-facts pyforge-atlas --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1) and `HERALD-REQ-57` (FR-16.4). Restored on the evidence of `archive-v6/epics.md` line 3314, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
