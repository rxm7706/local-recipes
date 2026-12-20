---
type: epic
title: "macOS is a first-class development host (spec-pyforge-steward CAP-175, CAP-5)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# macOS is a first-class development host (spec-pyforge-steward STEWRD-CAP-175, STEWRD-CAP-5)

## Description

Minted 2026-11-18 from the station Dream's entry of the same date on the operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW.. AND NOT LEAVE ANYTHING FOR LATER", "JUST USE ctranslate2 and remove the other one", "we should continue to support manticore and antigravity", "we still want to do everything in this session as one PR". Epic 125 made the preflight pass on the laptop; it left four deferred-work rows and 52 capability-probed skips. This epic removes their causes.
**HARD boundaries:**
- Every fix lands on branch `docs-full-refresh-2026-11-17`, the one PR (#2373); no row is left open for a later change unless the operator alone can close it.
- A compiled skill is updated by its own tool, a `SPEC.md` by its memlog and re-derive, a generated page by its generator.
- No assertion that holds on Linux is weakened.

## Outcome

Minted 2026-11-18 from the station Dream's entry of the same date on the operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW..

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 126` (ledger key `epic-126`: done).
