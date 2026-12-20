---
title: 'Deck facts refreshes every marked surface, not just the poster'
type: feature
ticket: 3
created: '2026-09-14'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: ['spec-deck-family-lockstep/SPEC.md']
warnings: []
deferred: []
declared_low_risk: false
verdict_mode: advisory
---

## Recovery note (2026-09-17)

This is the original pre-implementation intent-contract for Story 21.3, recovered
from an abandoned `bmad-loop` run's loop-home worktree (`~/.bmad-loops/pyforge-herald`)
after the story had already landed and merged -- drafted 2026-09-14, never promoted to
this tracked location. The story is `done`; some detail below (e.g. file paths) reflects
the plan as drafted, not necessarily the final implementation, which may have evolved
during dev/review. For the actual landing record, see `spec-deck-family-lockstep/.memlog.md`'s
2026-09-14/15 entries.

<intent-contract>

## Intent

**Problem:** `deck-facts --refresh` in Epic 20 only updates the poster. The Infographic head, Infographic Deck, executive summary and Marp sources carry marked facts but are not refreshed together.

**Approach:** Extend `deck_facts.py --refresh` to walk every marked surface — poster, head, Infographic Deck, exec summary, Marp sources — so one ledger change updates all surfaces atomically.

## Boundaries & Constraints

**Always:**
- All five surfaces refreshed in one command
- Same ledger source of truth
- Per-surface mismatch reporting
- Idempotent — second run changes nothing

**Never:**
- Hand-editing marked facts after automated refresh
- Partial refreshes

## Tasks & Acceptance

**Execution:**
- Extend `deck_facts.py --refresh` to iterate all five surfaces
- Implement `--check` to report per-surface mismatch counts
- Integration test: update one fact, run refresh on one deck, verify all five surfaces updated

**Acceptance Criteria:**
- `deck_facts --refresh` walks poster, head, deck, summary, marp
- `deck_facts --check` reports mismatch count per surface
- Running refresh twice produces no changes on second run
- All marked facts in output match current `facts.yaml`
- Part of CAP-2

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `155ec05450` (2026-09-10, "Story 21.3: mark sibling-dreams slug re-key done in sprint ledger."); also `8a704595df` (2026-08-30, "atlas: review-pass-3 fixups for --live-catalog contract (Story 21.3)"); also `97bc0c9d63` (2026-08-30, "atlas: add --live-catalog Tier 0 contract to inventory-quartet metrics (Story 21.3)"). Ledger row `21-3-deck-facts-refreshes-every-marked-surface-not-just-the-poster: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 21.3)

**Type:** feature • **Effort:** M • **Deps:** S-21.1, S-21.2 • **FR/AD:** `spec-deck-family-lockstep` CAP-2
**Surface:** `scripts/deck_facts.py` (surface discovery for `--check` / `--refresh`), `tests/scripts/test_deck_facts.py`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/specs/spec-deck-family-currency/facts-ledger.md` (the sweep's definition)
**Given** `--refresh` walks only `project/<Persona> Infographic standalone.html`, so a ledger move leaves the head, Infographic Deck, exec summary and marp sources stale and unreported — **When** both verbs walk every marked surface of the deck and report per surface — **Then** one `--refresh` after a tracked ledger changes leaves every surface at 0 `mismatch`, `--check` names the surface on every finding, and a deck whose extra surfaces carry no marks behaves exactly as today
**And** the `unvisited` cross-check and every skip reason apply per surface, so no surface can be silently missed
**And** *(absorbed 2026-09-14 from the folded Story 23.4 — `spec-design-sync-loop` CAP-4)* `--refresh` reports each literal it overrode **together with the value it replaced**, so a number a human retyped in Design and then lost to the ledger is visible in the run output, never silent

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-CAP-21` and `HERALD-CAP-32`. Restored on the evidence of `archive-v6/epics.md` line 776, the archived Story's `**FR/AD:**` field, which reads: `spec-deck-family-lockstep` CAP-2, which is `HERALD-CAP-21` (`cited_as`); the Story's acceptance clause absorbed from the folded Story 23.4 names `spec-design-sync-loop` CAP-4, which is `HERALD-CAP-32` (`cited_as`), at line 780.
