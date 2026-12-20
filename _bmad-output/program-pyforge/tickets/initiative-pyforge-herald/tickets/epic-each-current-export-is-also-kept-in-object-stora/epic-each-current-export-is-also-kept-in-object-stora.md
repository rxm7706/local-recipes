---
type: epic
title: "Each current export is also kept in object storage (spec-pyforge-herald CAP-54)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-54, HERALD-REQ-38, HERALD-REQ-39]
sources: []
companions: []
after: []
status: done
risk: low
---

# Each current export is also kept in object storage (spec-pyforge-herald HERALD-CAP-54)

## Description

Minted 2026-09-28 (night) from the station Dream's entry of the same night, which triaged the
airgapped-decks intake (`archive/docs/intake/airgapped_pptx_architecture_specification.md`). The
operator ruled that decks stay tracked and that each current export is *also* published to the
object store with a metadata row; bytes in PostgreSQL were rejected. Decisions D1–D4 are on the
Spec memlog, and AD-22 is new on the spine.

**Cross-station gate:** both stories are minted `blocked` until steward Story 74.1 has landed.
74.1 is the object-storage seam's first-consumer contract: the configuration names, the bucket and
prefix, and the Helm values. The operator flips the two keys. It is a ledger gate because
marshal's `Deps:` parser is station-local.

**HARD boundaries:**
- Decks stay tracked. AD-4 and HERALD-CAP-53's one-version rule do not change, and HERALD-CAP-35's downloads
  still build from tracked files.
- No bytes in PostgreSQL: no `BinaryField` and no `BYTEA`.
- `src/platform/` never imports `pyforge.*`, and the base herald package imports neither `django`
  nor the host's `config` modules.
- No `django-cors-headers`, and no route sends `Access-Control-Allow-Origin`.
- No new package path: the new modules live in `pyforge-herald` and `django-herald`.
- No steward-owned file is edited. The chart's bucket and prefix values and the seam contract are
  Story 74.1's.
- PostgreSQL stays at 17 (fnd:CUTOVR-CAP-12).
- Every story spec carries the `pyforge.herald.deck_publish` flag block, and every PR carries the
  `maintenance` label.

## Outcome

Minted 2026-09-28 (night) from the station Dream's entry of the same night, which triaged the airgapped-decks intake (`archive/docs/intake/airgapped_pptx_architecture_specification.md`).

## Requirements

- HERALD-CAP-54: each current export is also kept in object storage
- HERALD-REQ-38 (FR-10.1): `herald deck publish` shall stream each current export to object storage under its sha256 key, and never upload an unchanged export twice ← HERALD-CAP-54
- HERALD-REQ-39 (FR-10.2): Herald's station API shall list the published exports and stream one by its sha256, only to a caller with the herald role ← HERALD-CAP-54

## Done when

- Every story of this epic is done and requirements HERALD-CAP-54 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
