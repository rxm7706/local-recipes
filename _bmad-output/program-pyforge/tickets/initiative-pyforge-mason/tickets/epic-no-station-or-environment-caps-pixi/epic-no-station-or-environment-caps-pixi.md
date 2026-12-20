---
type: epic
title: "No station or environment caps pixi (spec-pyforge-mason CAP-30)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-30, MASON-REQ-52]
sources: []
companions: []
after: []
status: done
risk: low
---

# No station or environment caps pixi (spec-pyforge-mason MASON-CAP-30)

## Description

Minted 2026-09-28 from the station Dream's entry of the same name and the operator's ruling of that date: *"we should
loosen pyforge-mason to be >=0.80.0 with no cap -- we don't need to cap pixi in any station / environment"*. Mason's
`pixi >=0.80.0,<0.81` run-dependency was the only pixi ceiling in the repo. **HARD boundaries:** the root `pixi.toml` does
not change (its three pixi pins are already floors) and `environment.yaml` is not regenerated; conda-lock's own upstream
`virtualenv <21` cap is out of scope; steward Story 72.1 is amended separately and its planning files are not touched
here; no CFE surface changes.

## Outcome

Minted 2026-09-28 from the station Dream's entry of the same name and the operator's ruling of that date: *"we should loosen pyforge-mason to be >=0.80.0 with no cap -- we don't need to cap pixi in any station / environment"*.

## Requirements

- MASON-CAP-30: no station or environment caps pixi
- MASON-REQ-52 (FR-52): Every pixi dependency spec in the workspace shall be a floor, holding no environment below the pixi the rest of the workspace resolves. ← MASON-CAP-30

## Done when

- Every story of this epic is done and requirements MASON-CAP-30 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 20` (ledger key `epic-20`: done).
