---
type: epic
title: "The local preflight judges marshal's tests the way CI does"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-13]
sources: []
companions: []
after: []
status: done
risk: low
---

# The local preflight judges marshal's tests the way CI does

## Description

Minted 2026-10-12 from the station Dream's entry of the same date (two tests red the local preflight), on the
operator's ask "Do this task here: “Fix two marshal tests that red local pr-preflight”". Both tests guard shipped
behaviour, so no CAP is minted and no flag is added; it is a new epic because Epics 12 and 28, which shipped the two
tests, are `done`. **HARD boundaries:**
- Tests only: no file under `src/shared/packages/pyforge-marshal/src/` changes.
- NFR-P1's 5 s budget stays a wall-clock budget, and neither test is skipped, marked `slow` or retried to pass.
- The preflight's lane scratch naming is steward's and does not change; the tests stop depending on it.

## Outcome

Minted 2026-10-12 from the station Dream's entry of the same date (two tests red the local preflight), on the operator's ask "Do this task here: “Fix two marshal tests that red local pr-preflight”".

## Requirements

- MARSHL-CAP-13: seed check in CI

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-13 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 98` (ledger key `epic-98`: done).
