---
type: epic
title: "The object-storage seam gets its first consumer (spec-pyforge-steward CAP-163)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-163]
sources: []
companions: []
after: []
status: done
risk: low
---

# The object-storage seam gets its first consumer (spec-pyforge-steward STEWRD-CAP-163)

## Description

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's rulings of that date:
Herald's deck exports are the seam's first consumer, and bytes never go in PostgreSQL. `src/platform/config/object_storage.py`
(Story 50.3, STEWRD-CAP-97) shipped on 2026-09-10 with no consumer; Epic 50 is `done`, so this is a new epic. Story 74.1 is the
contract herald's Stories 29.1 and 29.2 wait on — they are minted `blocked` on "steward 74.1" in herald's ledger, and the
operator flips them when it lands (marshal's `Deps:` parser is station-local). **HARD boundaries:** `src/platform/` never
imports `pyforge.*`, and the chrome never imports the host's `config` package; the store is consumed and never a workload
the chart renders; credentials stay secret references (canopy:AD-19); no presigned URL, no new process, no second S3
client; PostgreSQL stays at 17; Herald's metadata table, its Liquibase changeset and its `herald deck publish` verb are
herald's, not this epic's.

## Outcome

Minted 2026-09-28 (night) from the station Dream's entry of the same name and the operator's rulings of that date: Herald's deck exports are the seam's first consumer, and bytes never go in PostgreSQL.

## Requirements

- STEWRD-CAP-163: the object-storage seam gets its first consumer: a station streams bytes in and out by sha256 key

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-163 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 74` (ledger key `epic-74`: done).
