---
type: epic
title: "The citation detector shows everything it knows (spec-fleet-consistency-standard CAP-6, fix)"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The citation detector shows everything it knows (spec-fleet-consistency-standard CAP-6, fix)

## Description

Minted 2026-09-14 from `DW-AD-CITATION-2026-09-14-2` — a fix on the MARSHL-CAP-112 detector Epic 32 shipped.
It is its own epic rather than a ninth story on Epic 32 because **a `done` epic stays `done`**: the
fleet has no precedent for a done roll-up carrying a non-done story, and `ledger-regression` (the
Doctor verdict that became a blocking CI step this morning) reads any `done → in-progress` key in
`origin/main..HEAD` as a regression — it fired on the first attempt, which had reopened `epic-32`.
The lesson is recorded so it is not re-learned: a fix on a shipped Spec gets a new epic, never a
reopened one. One story; the Spec's MARSHL-CAP-112 is the contract.

## Outcome

Minted 2026-09-14 from `DW-AD-CITATION-2026-09-14-2` — a fix on the MARSHL-CAP-112 detector Epic 32 shipped.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 43` (ledger key `epic-43`: done).
