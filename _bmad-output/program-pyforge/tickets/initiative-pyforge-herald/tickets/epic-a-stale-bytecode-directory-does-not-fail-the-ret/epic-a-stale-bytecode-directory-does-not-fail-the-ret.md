---
type: epic
title: "A stale bytecode directory does not fail the retired-transport test (spec-pyforge-herald CAP-4 and CAP-25, retired 2026-11-28; no capability text moves)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-4, HERALD-CAP-25]
sources: []
companions: []
after: []
status: done
risk: low
---

# A stale bytecode directory does not fail the retired-transport test (spec-pyforge-herald HERALD-CAP-4 and HERALD-CAP-25, retired 2026-11-28; no capability text moves)

## Description

Minted 2026-12-03 from the station Dream's entry of the same date, "a stale bytecode directory does not fail the retired-transport test", on the operator ruling of the same day ("Yes, fix both"). The steward effort of that date found one herald test red on a long-lived checkout and green in CI. No capability text moves.

**HARD boundaries:**
- No capability text moves: the test proves HERALD-CAP-4 and HERALD-CAP-25's retirement ("`transport/` leaves the tree"), realized with no text change.
- Only the test changes. No production code, no package manifest, no governance file.
- The new test fails before the change and passes after it, and a transport module or package that is really present still fails the check.
- No flag: Story 71.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-12-03 from the station Dream's entry of the same date, "a stale bytecode directory does not fail the retired-transport test", on the operator ruling of the same day ("Yes, fix both").

## Requirements

- HERALD-CAP-4: Design-Code-Bridge Framework.
- HERALD-CAP-25: the transport speaks the mcp SDK it actually has pinned

## Done when

- Every story of this epic is done and requirements HERALD-CAP-4, HERALD-CAP-25 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 71` (ledger key `epic-71`: done).
