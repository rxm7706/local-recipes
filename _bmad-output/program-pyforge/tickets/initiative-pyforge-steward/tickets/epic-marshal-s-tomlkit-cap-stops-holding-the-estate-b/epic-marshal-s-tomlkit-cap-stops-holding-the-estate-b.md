---
type: epic
title: "marshal's tomlkit cap stops holding the estate back (spec-pyforge-steward CAP-167)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-167]
sources: []
companions: []
after: []
status: done
risk: low
---

# marshal's tomlkit cap stops holding the estate back (spec-pyforge-steward STEWRD-CAP-167)

## Description

Minted 2026-12-04 from the station Dream's entry of the same date, on the operator's ruling of that day ("marshal's tomlkit cap — lift it"). pyforge-marshal's `tomlkit >=0.13,<0.13.3` was written to match dagster-dg-core's cap. dagster-dg-core 1.13.28 asks `<0.16,!=0.13.3`, so marshal's cap alone held every `estate` environment at tomlkit 0.13.2, and with it headroom-ai below 0.45.0.
**HARD boundaries:**
- The lock moves tomlkit and nothing else; headroom-ai's floor does not move in this epic.
- No capability text of `spec-pyforge-steward` moves.
- No flag (a chore).

## Outcome

Minted 2026-12-04 from the station Dream's entry of the same date, on the operator's ruling of that day ("marshal's tomlkit cap — lift it").

## Requirements

- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-167 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 162` (ledger key `epic-162`: done).
