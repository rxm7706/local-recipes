---
type: epic
title: "Eight portals, one prefix"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-9, STEWRD-REQ-10, UNIFY-CAP-3, UNIFY-CAP-6]
sources: []
companions: []
after: []
status: done
risk: low
---

# Eight portals, one prefix

## Description

Operators move between stations without changing origin. Warden relocates before Liquibase revokes app-role DDL (canopy:FR-9b sequencing).

## Outcome

Operators move between stations without changing origin.

## Requirements

- STEWRD-REQ-9 (FR-9): Reconciled push ← STEWRD-CAP-2, STEWRD-CAP-168
- STEWRD-REQ-10 (FR-10): Dry-run ← STEWRD-CAP-2, STEWRD-CAP-168
- UNIFY-CAP-3: Every station shall be reachable as a Lane 2 application under the one host, so an operator moves between stations without re-authenticating or changing origin.
- UNIFY-CAP-6: Portals shall reach their station services through a shared client that carries the end user's identity as a signed, audience-bound assertion, not a trusted header.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-9, STEWRD-REQ-10 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 19` (ledger key `epic-19`: done).
