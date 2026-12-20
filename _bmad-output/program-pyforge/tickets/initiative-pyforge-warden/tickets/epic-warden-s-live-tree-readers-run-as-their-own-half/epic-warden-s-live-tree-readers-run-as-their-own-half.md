---
type: epic
title: "Warden's live-tree readers run as their own half (relay of spec-pyforge-steward:CAP-175; decision D2)"
parent: initiative-pyforge-warden
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden's live-tree readers run as their own half (relay of spec-pyforge-steward:STEWRD-CAP-175; decision D2)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit). Decision D2 of the
2026-11-10 cutover readiness plan relays steward's capability that each station suite runs as its package-local and
live-tree halves. Seven warden test modules read this repository outside the package, so the suite cannot serve a
second root as an oracle as it stands, and two of them skip when the tree is absent, so their guard cannot fire. Warden
mints no CAP and registers no FR for this epic: the capability is steward's, in the relay shape of doctor Story 55.4.
**HARD boundaries:**
- Test-only: no product behaviour changes.
- The pixi task halves, the workflow job, the trigger map and the coverage merge are steward Stories 124.1 and 124.2's.
- In the live-tree half a missing tree is a failure, not a skip.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit).

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 27` (ledger key `epic-27`: done).
