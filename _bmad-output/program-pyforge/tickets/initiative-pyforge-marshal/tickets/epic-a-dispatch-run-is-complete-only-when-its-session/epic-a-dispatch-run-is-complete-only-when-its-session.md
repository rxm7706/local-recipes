---
type: epic
title: "A dispatch run is complete only when its session has really ended"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-160]
sources: []
companions: []
after: []
status: done
risk: low
---

# A dispatch run is complete only when its session has really ended

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (completed while the session ran), on the operator's
ruling "Yes, mint it (Recommended)". Each story fixes one defect of shipped behaviour under the capability that shipped
it, so no CAP is minted and no flag is added. It is a new epic because the behaviour it fixes spans Epics 22, 28 and
83, which are all `done`. **HARD boundaries:** completion stays judged from git and process facts, never from the
session's own report (AD-75, AD-9); a fact the supervisor cannot settle never reads as done (AD-8); the supervisor
never signals or reads a process it cannot prove belongs to the run; landing, verification, the fix turn and Story
83.18's hold do not change.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (completed while the session ran), on the operator's ruling "Yes, mint it (Recommended)".

## Requirements

- MARSHL-CAP-160: completion is judged from git and process facts, never self-reports

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-160 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 90` (ledger key `epic-90`: done).
