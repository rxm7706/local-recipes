---
type: epic
title: "Object storage is consumable, without pyforge operating it (spec-platform-object-storage-kind)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-96]
sources: []
companions: []
after: []
status: done
risk: low
---

# Object storage is consumable, without pyforge operating it (spec-platform-object-storage-kind)

## Description

Minted 2026-09-10 via `bmad-correct-course`
(`sprint-change-proposal-2026-09-10-ad-1-object-storage-exception.md`, seeded from
`docs/dreams/platform-object-storage-kind.md`). **STEWRD-CAP-94** (the AD-1 exception itself) is
**already landed** by that correct-course pass, not a separate story: `spec-pyforge-
unifying-strategy/SPEC.md`'s AD-1 gained a dated, bounded exception bullet — S3-compatible
object storage is permitted **consumed**, never **self-hosted** — production target NetApp
StorageGRID (ops-provided, externally operated), and `stack.md`'s own "Never" line was
qualified to match. Stories 50.1-50.3 below decompose the Spec's remaining STEWRD-CAP-95..4:
local-dev equivalent Silo (default) / Garage (alternative), both pixi-installable. Does not
reopen Lane 1 media's own RWX-PVC answer (2026-09-05); no consumer is wired to the new
capability in this epic.

## Outcome

Minted 2026-09-10 via `bmad-correct-course` (`sprint-change-proposal-2026-09-10-ad-1-object-storage-exception.md`, seeded from `docs/dreams/platform-object-storage-kind.md`).

## Requirements

- STEWRD-CAP-96: Local-dev object storage is pixi-provisioned

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-96 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 50` (ledger key `epic-50`: done).
