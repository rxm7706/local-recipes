---
type: epic
title: "A follow-up review a landing recommends is carried, never dropped (spec-pyforge-marshal CAP-275)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-275, MARSHL-REQ-221]
sources: []
companions: []
after: []
status: done
risk: low
---

# A follow-up review a landing recommends is carried, never dropped (spec-pyforge-marshal MARSHL-CAP-275)

## Description

Minted 2026-09-28 from the station Dream's 2026-09-19 (the third drain) entry, item (5). A dispatched session that ends `done`
with `followup_review_recommended: true` has the flag copied into the tracked spec (MARSHL-CAP-250, Story 51.2), and then nothing
acts on it. Its only reader is the re-dispatch guard of a `done` story, and a drain never re-dispatches a `done` key. 51.3
landed on 51.2's files with no review (`DW-FU-51-2-1`). Measured 2026-09-28: 210 tracked specs read `done` with the flag
true, and 181 of them are carried by nothing. A new epic because Epic 51 is `done`. **HARD boundaries:** marshal carries the
recommendation and never re-interprets it (the flag's meaning stays bmad-build-auto's). The carry is a tracked row, never a
dispatch. A failed write is journaled and never refuses a landing after its merge. `scripts/deferred_work_intake.py`
(spec-pyforge-doctor) is unchanged. The backfill never marks a review owed where the repository cannot show the landing
route.

## Outcome

Minted 2026-09-28 from the station Dream's 2026-09-19 (the third drain) entry, item (5).

## Requirements

- MARSHL-CAP-275: a follow-up review a landed story recommends is carried into the deferred-work ledger, never dropped
- MARSHL-REQ-221 (FR-221): `dispatch_land_finalize` shall carry the follow-up review that a landed story recommends into the deferred-work ledger ← MARSHL-CAP-275

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-275 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 66` (ledger key `epic-66`: done).
