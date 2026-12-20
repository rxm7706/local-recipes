---
title: '67.19: The Warden deck states the present'
type: chore
ticket: 19
created: '2026-11-28'
status: done
story: 67-19-the-warden-deck-states-the-present
spec: spec-pyforge-herald
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'presentations/pyforge-warden/**'
  - '_bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-67-19-the-warden-deck-states-the-present.md'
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

**Problem:** The Warden deck states an earlier tree; among them, it names the `--doctor` flag, renamed `--self-check`.

**Approach:** Refresh it with the refresh run and rewrite its prose to the present.

Ledger key: `67-19-the-warden-deck-states-the-present`. Type / Effort / Deps: docs / L / S-67.5, S-67.6, S-67.7, S-67.1. Flag: none (`spec-feature-flag-governance` Q1: documentation).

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

**Given** the Warden deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it names the `--doctor` flag, renamed `--self-check`
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-warden`, `deck-facts pyforge-warden --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved

</intent-contract>

## Verification

**Commands:**
- `pixi run -e pyforge-guild python scripts/deck_currency.py --root . --json` -- expected: exit 0, and no finding names presentations/pyforge-warden/
- `pixi run -e pyforge-guild deck-facts pyforge-warden --check` -- expected: exit 0
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0

## Binding

- Dream: `docs/dreams/pyforge-herald.md`, the 2026-11-28 entry (herald's outputs state the present and stay current).
- Epic: Epic 67, Story 67.19. Ledger key `67-19-the-warden-deck-states-the-present`, minted `backlog`; one pull request with steward Epic 152, doctor Epic 74, scribe Epic 40 and marshal Epic 132.

## Spec Change Log

- 2026-11-28: minted with the Epic 67 chain on the operator rulings of 2026-11-28.
- 2026-11-28: refresh run done; every surface rewritten to the present and re-derived (`--self-check` for the retired `--doctor` spelling; four live axes and two vision axes; the exit enum with a `warn` under `--warn-as-error`; HERALD-CAP-1..29, all shipped). `deck_currency.py` reports no finding in `pyforge-warden`; `deck-facts pyforge-warden --check` reads 0 mismatch; the deck's strict `xfail` in `test_deck_history.py` now XPASSes (its removal is the integrating session's). Moved to `in-review`.
- 2026-11-28: review fixes. The deck no longer claims `requirements.txt` and the PyPI lockfiles (poetry, pdm, uv, Pipfile, pylock) are read natively: it states the manifests `discovery._DISCOVERED_KINDS` holds (pyproject.toml, pixi.toml, environment.yml/.yaml, meta.yaml, recipe.yaml, pixi.lock, conda-lock.yml) plus the flag-gated non-Python lockfiles, that a pyproject.toml contributes its `[project]` dependencies (deptry reads the file natively; osv-scanner reads the pinned requirements Warden synthesizes), and that the PyPI files are not discovered; the uv integration row is dropped; the manifests slide is relabelled "The manifests" (fragment `15-the-manifests.html` replaces `15-six-manifests.html`). Applied to the poster, the deck prototype (slides re-extracted), the Marp deck, infographic and both narrations; the README measurement row reads the measured 34040 px. `deck-facts --check` 0 unmarked / 0 mismatch / 0 drifted; `deck-currency` shows only `input-hash` findings on the derived files, re-derived by the integrating session.
- 2026-11-28: done. The branch was read by six independent adversarial reviewers; their findings were fixed in two rounds, each round verified by a separate reviewer, and every deck re-derived after the fixes.

## Criteria from v6 epics.md (Story 67.19)

As anyone the deck is shown to,
I want the Warden deck to say what the tree is today,
So that the deck can be shown without a correction.

**Type:** docs • **Effort:** L • **Deps:** S-67.5, S-67.6, S-67.7, S-67.1 • **FR/AD:** spec-pyforge-herald HERALD-CAP-65, HERALD-CAP-66 (minted 2026-11-28); FR-16.1 ← HERALD-CAP-65; FR-16.4 ← HERALD-CAP-66; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: documentation)
**Surface:** `presentations/pyforge-warden/**`
**Spec:** `planning-artifacts/specs/spec-67-19-the-warden-deck-states-the-present.md`
**Given** the Warden deck's prose, facts and exports were last derived against an earlier tree and its prose names things the tree no longer has; among them, it names the `--doctor` flag, renamed `--self-check`
**When** a refresh run merges any artifact edits by hand, re-derives its facts and derived files from hashed inputs, and rewrites every surface (the React/JSX deck, the poster, the Infographic Deck, the Executive Summary, the Marp sources and the narration extract) to state the present
**Then** `deck_currency.py` reports no finding in `pyforge-warden`, `deck-facts pyforge-warden --check` reads 0 mismatch, and `test_deck_history.py` passes for the deck with its `xfail` mark removed
**And** its README ledger is one current row, and a pptx is re-exported only where its input hash moved
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-54` (FR-16.1) and `HERALD-REQ-57` (FR-16.4). Restored on the evidence of `archive-v6/epics.md` line 3458, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-65, CAP-66 (minted 2026-11-28); FR-16.1 ← CAP-65; FR-16.4 ← CAP-66; no AD moves
