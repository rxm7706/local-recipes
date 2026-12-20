---
title: '67.12: The Genesis deck states the present'
type: chore
ticket: 12
created: '2026-11-28'
status: done
story: 67-12-the-genesis-deck-states-the-present
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/pyforge-genesis/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-12-the-genesis-deck-states-the-present.md'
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

**Problem:** The Genesis deck states an earlier tree; among them, it says Mason has no station skill, where `.claude/skills/pyforge-mason/` is Mason's.

**Approach:** Refresh it with the refresh run and rewrite its prose to the present.

Ledger key: `67-12-the-genesis-deck-states-the-present`. Type / Effort / Deps: docs / L / S-67.5, S-67.6, S-67.7. Flag: none (`spec-feature-flag-governance` Q1: documentation).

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

**Given** the Genesis deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it says Mason has no station skill, where `.claude/skills/pyforge-mason/` is Mason's
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-genesis`, `deck-facts pyforge-genesis --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/deck_currency.py --root . --json` -- expected: exit 0, and no finding names presentations/pyforge-genesis/
- `pixi run -e pyforge-guild deck-facts pyforge-genesis --check` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.12. Ledger key `67-12-the-genesis-deck-states-the-present`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: refreshed (wave 4 lane): every surface rewritten to the present and re-derived; `deck-currency --deck pyforge-genesis` current with 0 findings, `deck-facts --check` 0 mismatch, the deck's strict xfail in `test_deck_history.py` XPASSes (its removal is the integrating change's); status `in-review`.
- 2026-11-28: review fixes: the poster states the Guildhall as an open referent in the cover strip, § 03, § 07 (lede, topology box) and the human's seat (§ 09, § 22), and drops the `Guildhall → the human` seam row (charter `SPEC.md` open question); "the board derives what is happening from live build lines" (§ 11, § 12) now names the fleet report, which derives it from each station's ledger and the runs Marshal reports live, and the same sentence in `docs/dreams/README.md` names `fleet-picture`; the infographic-deck narration's Scene 10 follows the poster. `deck-facts --refresh` re-run; `deck-currency` reads 0 findings but the four `input-hash` stamps, re-derived by the integrating change.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.12)

As anyone the deck is shown to,
I want the Genesis deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; FR-16.4 ← HERALD-CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-genesis/**`
**Spec:** `planning-artifacts/specs/spec-67-12-the-genesis-deck-states-the-present.md`
**Given** the Genesis deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it says Mason has no station skill, where `.claude/skills/pyforge-mason/` is Mason's
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-genesis`, `deck-facts pyforge-genesis --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1) and `HERALD-REQ-57` (FR-16.4). Restored on the evidence of `archive-v6/epics.md` line 3346, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
