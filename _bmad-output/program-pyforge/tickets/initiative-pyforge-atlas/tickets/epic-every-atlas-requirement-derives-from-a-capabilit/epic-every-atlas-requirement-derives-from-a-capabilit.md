---
type: epic
title: "Every atlas requirement derives from a capability (spec-pyforge-atlas CAP-72; spec-one-chain-per-station CAP-5 amended)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-18, ATLAS-CAP-72]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every atlas requirement derives from a capability (spec-pyforge-atlas ATLAS-CAP-72; spec-one-chain-per-station CHNSTN-CAP-5 amended)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it"; the ruling sheet accepted in full). Story 41.1 mints ATLAS-CAP-72 from the Constraint FR-15 used to cite, points FR-15 at it, lets AD-16 carry the Constraint, and restores the 86 capability bullets the 2026-09-17 fold cut at their first line. Stories 41.2 (the satellite FR ids leave the kernel's id space; ruling (d): minted `backlog`, not built in the one-PR effort) and 41.3 (the ten NFRs name the capabilities they bound; ruling (c)) are the atlas owners of the two rows the upgraded `fr-without-cap` baseline still carries. A chore epic under `spec-one-chain-per-station` CHNSTN-CAP-5 as amended; one new CAP (ATLAS-CAP-72), no flag.
**HARD boundaries:**
- No CAP is renumbered or removed; ATLAS-CAP-72 is appended after ATLAS-CAP-71 with the Constraint as provenance.
- No kernel FR moves; 41.2 renumbers only the two satellite series, with a committed re-key map.
- `SPEC.md` is never hand-edited: memlog decision, then the anchor-asserting script render, both self-validate passes logged.

*Amended 2026-11-10 (cutover readiness; operator rulings of 2026-11-10, `docs/dreams/pyforge-unifying-strategy.md` § Realization log): the Unity and Wasm satellites (ATLAS-CAP-18..ATLAS-CAP-31) are retired, never built, and their planning text stays on A as history. Story 41.2 is re-scoped: it renumbers nothing, and the two satellite sections of the PRD become dated `Fold provenance` record sections, so the second boundary's re-key map is not written. Story 41.3 is retired, never dispatched: its ten NFR lines are the Unity satellite's, and the 48 first-defined satellite ids it owned in the FR baseline stay there as history (DW-atlas-46-1-9, which Story 46.1 writes).*

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it"; the ruling sheet accepted in full).

## Requirements

- ATLAS-CAP-18: The Workspace shall let an engineer declare one root from which Environments compose from named Features, every Package having an owner (retired, never built)
- ATLAS-CAP-72: An operator or agent shall provision every atlas component from conda-forge through `pixi.toml`, scaffolded by `nebi`, on the Python 3.14 floor, including air-gapped

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-18, ATLAS-CAP-72 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 41` (ledger key `epic-41`: in-progress).
