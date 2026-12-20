---
type: epic
title: "The live backend — a ship records itself"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-37, HERALD-CAP-39]
sources: []
companions: []
after: []
status: done
risk: low
---

# The live backend — a ship records itself

## Description

**Value delivered.** The full-spec version of Moments 2-4 the 2026-08-08 pivot deferred: a
real database, a webhook endpoint CI calls, and scheduled jobs — so an unrecorded ship stops
being indistinguishable from no ship. Decomposes `spec-herald-moments-2-4-live-backend`.
**Operator go: 2026-08-10, in-session** ("herald live-backend"), answering the Spec's own
leading question (is there real pull?) — the prior session's queue record is corroborating,
not load-bearing.

**Two Spec constraints this epic must not lose** (both dropped by an earlier draft and
restored on blind review):
1. **The concurrency prerequisite is real and first.** Every shipped storage module inherits
   `state.py`'s unlocked whole-file read-modify-write (DW-1-4-2): two writers silently drop
   an update. That is a live bug the moment ANY second writer exists — including this epic's
   own webhook. S-13.1 is a hard prerequisite, not a nicety.
2. **The serverless intermediates come first, or their skip is justified in writing.** The
   Spec names cheaper steps (`herald snapshot`, telemetry-derived defaults, locking +
   hook-triggered CLI) and says the full backend "should not be built ahead of them without
   new justification". S-13.2 carries that decision as its first AC.

**Cross-station dependency:** hosting adopts Steward's pattern (decided 2026-08-09) —
`spec-secure-live-dashboards`, decomposed as steward Epic 9. S-13.4's webhook rides that
pattern's trust boundary; it depends on `steward:S-9.1`.

## Outcome

Value delivered.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
