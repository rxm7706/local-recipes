---
type: epic
title: "Dispatch reads the Cursor hook record through the repo overlay (spec-pyforge-marshal CAP-306)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-306]
sources: []
companions: []
after: []
status: done
risk: low
---

# Dispatch reads the Cursor hook record through the repo overlay (spec-pyforge-marshal MARSHL-CAP-306)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "the repo overlay carries the Cursor hook record it replaces", on operator ruling D60 of 2026-11-30 (section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`). The tracked overlay `_bmad-output/harness-profiles/cursor.toml` replaces the packaged Cursor profile whole and carries no hook record, so every unattended Cursor dispatch from this repository has been refused since Story 135.1 merged. One story, one PR, ahead of Phase 3; Epic 136 is the unmerged Phase 3 branch's (`harness-parity-phase3`). No capability text moves.

**HARD boundaries:**
- No capability text moves: MARSHL-CAP-306 is realized with no text change.
- The overlay's record is the packaged 2026-11-30 record, copied verbatim. No new record is written, and the overlay's argv does not change.
- An overlay record that differs from the packaged one, or names one where the packaged profile has none, stays a recorded load error (AD-27).
- No flag (`type: fix`, `spec-feature-flag-governance` Q1); no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "the repo overlay carries the Cursor hook record it replaces", on operator ruling D60 of 2026-11-30 (section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`).

## Requirements

- MARSHL-CAP-306: an unattended dispatch runs only on a harness whose deny hook is live-verified

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-306 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 137` (ledger key `epic-137`: done).
