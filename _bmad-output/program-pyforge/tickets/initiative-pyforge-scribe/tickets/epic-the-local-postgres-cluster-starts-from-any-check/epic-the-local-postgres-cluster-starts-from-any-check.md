---
type: epic
title: "The local Postgres cluster starts from any checkout (spec-pyforge-scribe CAP-31)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-31]
sources: []
companions: []
after: []
status: done
risk: low
---

# The local Postgres cluster starts from any checkout (spec-pyforge-scribe SCRIBE-CAP-31)

## Description

Minted 2026-09-25 from the station Dream's entry of the same date (found landing PR #1605). A
new epic because Epic 21 carries a different capability (`fnd:CUTOVR-CAP-15`). One story. **HARD
boundaries:** the data directory stays under the checkout's `var/scribe-pg/`; port 5433 and the
DSN `tests/unit/conftest.py` hard-codes do not change; no container. (amended 2026-11-01: Story 22.2
added, a fix from the EGM fleet audit, marshal Story 113.7.)

## Outcome

Minted 2026-09-25 from the station Dream's entry of the same date (found landing PR #1605).

## Requirements

- SCRIBE-CAP-31: the local Postgres cluster starts from any checkout

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-31 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 22` (ledger key `epic-22`: done).
