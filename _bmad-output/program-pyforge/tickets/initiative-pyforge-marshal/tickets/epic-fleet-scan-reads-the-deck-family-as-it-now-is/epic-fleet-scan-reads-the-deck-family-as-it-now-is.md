---
type: epic
title: "fleet_scan reads the deck family as it now is (spec-pyforge-marshal CAP-60 amended)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-60]
sources: []
companions: []
after: []
status: done
risk: low
---

# fleet_scan reads the deck family as it now is (spec-pyforge-marshal MARSHL-CAP-60 amended)

## Description

Minted 2026-11-28 from the station Dream's entry of the same date ("fleet_scan reads the deck family as it now is") on the operator's rulings of 2026-11-28: "retire the four never-built decks", of deckcraft "Retire it too", and "Everything in one PR". Herald's Epic 67 moves five decks to `archive/presentations/` and retires the Design-wrapped infographic head; `scripts/fleet_scan.py` is the reader that must follow first (CHAIN-STANDARD § 11, readers follow the move), so herald Story 67.2's `git mv` depends on Story 132.1. No FR cites MARSHL-CAP-60, so the PRD does not move.
**HARD boundaries:**
- `_PROJECT_OVERRIDES` and every project-resolution answer stay: `presenton-pixi-image`, `wasm-analytics-stack`, `unity-data-stack` and `pyforge-genesis` name absorbed projects, not decks, and the conda-forge-expert test asserts them. `_PITCH_CHECK` keeps its six names.
- No flag (a fix, `spec-feature-flag-governance` Q1). The doctor roster test is the one file of another station's surface this story edits; the landing's surface reconcile names it on `spec-pyforge-doctor`'s memlog, and no other station's capability, requirement or ledger moves.

## Outcome

Minted 2026-11-28 from the station Dream's entry of the same date ("fleet_scan reads the deck family as it now is") on the operator's rulings of 2026-11-28: "retire the four never-built decks", of deckcraft "Retire it too", and "Everything in one PR".

## Requirements

- MARSHL-CAP-60: every run visible

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-60 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 132` (ledger key `epic-132`: done).
