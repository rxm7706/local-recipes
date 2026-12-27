---
type: epic
title: "A plain run fills every dataset a public source serves (spec-pyforge-atlas CAP-64, FR-72)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-64, ATLAS-REQ-72]
sources: []
companions: []
after: []
status: done
risk: low
---

# A plain run fills every dataset a public source serves (spec-pyforge-atlas ATLAS-CAP-64, FR-72)

## Description

Minted 2026-10-18 from the station Dream's entry of that date (atlas fills its own data) and the operator's rulings
recorded on the Spec's memlog: public sources go live in-package by default; credentialed requests only under
`PYFORGE_ATLAS_CREDENTIALED=1`; BigQuery stays off. The unattended refresh of 2026-10-17 left 40 of the 57 Parquet
datasets on disk at 0 rows. Every source, its datasets, its legacy phase and its parity measure: the Spec companion
`live-sources.md`. **HARD boundaries:**
- The no-inline-IO denylist (`tests/unit/catalog/test_no_inline_io.py`) does not change: fetches compose
  `kedro_datasets.api.APIDataset` or run a subprocess through `pyforge.core.process`.
- An unreachable endpoint keeps last-good and marks stale (AD-13); no gate, test or CI job makes a network call
  (recorded responses and fixtures only, AD-11), and none sets `PYFORGE_ATLAS_CREDENTIALED`.
- A `fix` story restores a source that was meant to work and needs no flag; a `feature` story ships behind
  `pyforge.atlas.live_public_sources`, whose OFF state is today's behaviour (the store keeps last-good, offline).
- Each story records its parity measure against the legacy `conda_forge_atlas.db` figure of the same day in its story spec.

## Outcome

Minted 2026-10-18 from the station Dream's entry of that date (atlas fills its own data) and the operator's rulings recorded on the Spec's memlog: public sources go live in-package by default; credentialed requests only under `PYFORGE_ATLAS_CREDENTIALED=1`; BigQuery stays off.

## Requirements

- ATLAS-CAP-64: a plain run fills every dataset a public source serves
- ATLAS-REQ-72 (FR-72): A plain Atlas run shall fill every dataset that a public source serves ← ATLAS-CAP-64

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-64 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 34` (ledger key `epic-34`: done).
