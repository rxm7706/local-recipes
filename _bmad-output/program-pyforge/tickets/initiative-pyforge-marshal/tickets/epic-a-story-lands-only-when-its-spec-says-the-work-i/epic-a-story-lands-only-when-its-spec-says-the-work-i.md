---
type: epic
title: "A story lands only when its spec says the work is finished and its review did not fail"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-169]
sources: []
companions: []
after: []
status: done
risk: low
---

# A story lands only when its spec says the work is finished and its review did not fail

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (a failed review landed), on the operator's ruling
"Yes, mint it (Recommended)". Each story fixes one defect of shipped behaviour under the capability that shipped it, so
no CAP is minted and no flag is added. It is a new epic because the behaviour it fixes spans Epics 29, 79 and 83, which
are all `done`. **HARD boundaries:** marshal never lands, finalizes or launches a session for a story it refuses; it
never edits a story spec's status, Review Triage Log or ledger key to get past its own gate; a refusal is never
journaled as a `dispatch-land` entry; the supervisor's first-run landing and Story 83.18's hold do not change.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (a failed review landed), on the operator's ruling "Yes, mint it (Recommended)".

## Requirements

- MARSHL-CAP-169: after harness exit, at most one follow-up review, then land

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-169 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 89` (ledger key `epic-89`: done).
