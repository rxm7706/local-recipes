---
type: epic
title: "Kedro catalog expansion — self-contained inventory data plane"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-37, ATLAS-CAP-38, ATLAS-CAP-39, ATLAS-CAP-40, ATLAS-CAP-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# Kedro catalog expansion — self-contained inventory data plane

## Description

**Spec binding.** Decomposes `spec-atlas-kedro-catalog-expansion` CAP-1..4 (+ optional ATLAS-CAP-40..6) —
`docs/dreams/atlas-kedro-catalog-expansion.md`. Makes pyforge-atlas bootstrap and materialize
the public index + identity export Parquet the inventory quartet consumes via `--live-catalog`,
without `conda_forge_atlas.db` on the Kedro path. **Renumbered 2026-08-29** from draft Epic 18 to avoid
collision with Epic 18 (Kedro hooks) in this file.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 20` (ledger key `epic-20`: done).
