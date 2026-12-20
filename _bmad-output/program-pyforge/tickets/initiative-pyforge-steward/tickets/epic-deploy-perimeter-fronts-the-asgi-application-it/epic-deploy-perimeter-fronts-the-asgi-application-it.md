---
type: epic
title: "`deploy perimeter` fronts the ASGI application it is given (fix under CAP-114)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-114]
sources: []
companions: []
after: []
status: done
risk: low
---

# `deploy perimeter` fronts the ASGI application it is given (fix under STEWRD-CAP-114)

## Description

Minted 2026-10-10 from the station Dream's entry of the same date (local host) and the operator's ruling "go with option
1, local host". `steward deploy perimeter` renders a hardcoded `myproject.asgi:application` into its daphne unit, so it
cannot front Herald's webhook host, which herald's Story 19.2 now runs on this machine's local stack. A defect against
STEWRD-CAP-114 (the perimeter, Story 9.5), so no CAP is minted; a new epic because Epic 9 is `done`. **HARD boundaries:** local
only (the duty renders files; nothing is deployed, nothing leaves the repository); without the new flag every render is
byte-identical to today's; herald's code and its re-scope of Story 19.2 are herald's chain.

## Outcome

Minted 2026-10-10 from the station Dream's entry of the same date (local host) and the operator's ruling "go with option 1, local host".

## Requirements

- STEWRD-CAP-114: the deployment perimeter ships with the pattern

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-114 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 86` (ledger key `epic-86`: done).
