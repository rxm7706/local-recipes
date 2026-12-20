---
type: epic
title: "The ledger union heal merges the base, so the merge it retries is clean (spec-pyforge-marshal CAP-269)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-269, MARSHL-REQ-215]
sources: []
companions: []
after: []
status: done
risk: low
---

# The ledger union heal merges the base, so the merge it retries is clean (spec-pyforge-marshal MARSHL-CAP-269)

## Description

Minted 2026-09-27 (evening) from the follow-up on the station Dream's (evening) entry, raised by Story 58.1's review:
with conflicts visible, the union heal was reachable and fell short — a single-parent union commit clears a same-row
status conflict but not adjacent added rows, and it was pushed regardless. A new epic because Epic 58 rolled up to
`done`. **HARD boundaries:** a conflict outside the landing project's ledger is never committed or pushed — it aborts
the merge and escalates by name; the local-`main` advance is unchanged; a conflicted merge still never lands.

## Outcome

Minted 2026-09-27 (evening) from the follow-up on the station Dream's (evening) entry, raised by Story 58.1's review: with conflicts visible, the union heal was reachable and fell short — a single-parent union commit clears a same-row status conflict but not adjacent added rows, and it was pushed regardless.

## Requirements

- MARSHL-CAP-269: the ledger union heal merges the base, so the merge it retries is clean
- MARSHL-REQ-215 (FR-215): The landing heal shall probe `refs/remotes/origin/main` after a fetch and union only the memlogs, the deferred-work ledger, the flag registries and the team-memory index ← MARSHL-CAP-269

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-269 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 59` (ledger key `epic-59`: done).
