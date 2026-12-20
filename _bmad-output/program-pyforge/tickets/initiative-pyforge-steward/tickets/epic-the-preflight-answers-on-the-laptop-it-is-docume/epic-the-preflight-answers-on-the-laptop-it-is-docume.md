---
type: epic
title: "The preflight answers on the laptop it is documented for (spec-pyforge-steward CAP-175)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-175]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight answers on the laptop it is documented for (spec-pyforge-steward STEWRD-CAP-175)

## Description

Minted 2026-11-17 from the station Dream's entry of the same date, *the laptop preflight*, on the operator's ruling ("why cant we fix all the underlying issues?", "Same PR"). A full-scope `pr-preflight` on macOS is red on 13 lanes and about 45 tests that Linux CI never sees; the causes are five, and they are fixed on branch `docs-full-refresh-2026-11-17`, the documentation refresh's one PR (doctor Epic 59).
**HARD boundaries:**
- A test is made to pass where the host can do what it asks. Where it cannot, the test probes the capability (can this git take these bytes, can this filesystem hold this name, is this tool here) and says so; it never skips by platform name.
- No assertion is weakened on Linux: every lane that is green in CI today stays green with the same test count.
- No dependency is added or moved: `pixi.toml` and `pixi.lock` do not change in this epic.

## Outcome

Minted 2026-11-17 from the station Dream's entry of the same date, *the laptop preflight*, on the operator's ruling ("why cant we fix all the underlying issues?", "Same PR").

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-175 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 125` (ledger key `epic-125`: done).
