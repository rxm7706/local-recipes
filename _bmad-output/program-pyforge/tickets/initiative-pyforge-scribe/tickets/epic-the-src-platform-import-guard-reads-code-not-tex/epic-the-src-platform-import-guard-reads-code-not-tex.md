---
type: epic
title: "The src/platform import guard reads code, not text (spec-pyforge-scribe CAP-31; relay of spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-31]
sources: []
companions: []
after: []
status: done
risk: low
---

# The src/platform import guard reads code, not text (spec-pyforge-scribe SCRIBE-CAP-31; relay of spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "fix the scribe guard too".
**HARD boundaries:**
- A real `pyforge` import under `src/platform/` still fails the guard.
- Steward's twin guard is the reference; no other station's guard changes.

## Outcome

Minted 2026-11-21 from the station Dream's entry of the same date on the operator, 2026-11-21: "fix the scribe guard too".

## Requirements

- SCRIBE-CAP-31: the local Postgres cluster starts from any checkout
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-31 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 34` (ledger key `epic-34`: done).
