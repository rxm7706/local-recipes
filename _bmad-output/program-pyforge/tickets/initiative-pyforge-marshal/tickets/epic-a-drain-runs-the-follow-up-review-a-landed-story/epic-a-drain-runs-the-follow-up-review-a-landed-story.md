---
type: epic
title: "A drain runs the follow-up review a landed story recommended (spec-pyforge-marshal CAP-281)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-281, MARSHL-REQ-228]
sources: []
companions: []
after: []
status: done
risk: low
---

# A drain runs the follow-up review a landed story recommended (spec-pyforge-marshal MARSHL-CAP-281)

## Description

Minted 2026-09-28 (evening) from the station Dream's entry of the same name. MARSHL-CAP-275 (Story 66.1) carries
`followup_review_recommended: true` into an open `DW-FRR-<story>` row, and nothing runs the review. A drain never dispatches a
`done` key. Beyond the queue, a review run on a `done` story would read finished on its first supervisor tick
(`judge_dispatch_completion` returns COMPLETED on `story_merged_on_main`, which the first landing satisfies), and `dispatch land`
would answer ALREADY_LANDED for the same reason — so the run semantics come first (73.1), the scheduling second (73.2). A new
epic because Epic 66 carries the row, not the run. **HARD boundaries (the respawn trap):** the DW row's state gates a follow-up,
never the ledger — the key stays `done` throughout, is never flipped and never re-enters the backlog; a closed or absent row is
never dispatched; a follow-up never chains another (step 04 leaves the flag `false`). **Amended 2026-09-28 (operator ruling):**
a drain campaign queues at most `dispatch.max_followup_reviews_per_campaign` follow-ups (default 2), newest landings first; the
rest wait for later campaigns (Story 73.2).

## Outcome

Minted 2026-09-28 (evening) from the station Dream's entry of the same name.

## Requirements

- MARSHL-CAP-281: a drain runs the follow-up review a landed story recommended, gated by its deferred-work row, never by the ledger
- MARSHL-REQ-228 (FR-228): A drain shall treat a run on a `done` spec whose `followup_review_recommended` is true as a follow-up review run ← MARSHL-CAP-281

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-281 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 73` (ledger key `epic-73`: done).
