---
type: epic
title: "The review's atlas defects are reproduced, then fixed (spec-pyforge-atlas CAP-13, CAP-55, CAP-65, CAP-66, CAP-73)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-13, ATLAS-CAP-55, ATLAS-CAP-65, ATLAS-CAP-66, ATLAS-CAP-73]
sources: []
companions: []
after: []
status: done
risk: low
---

# The review's atlas defects are reproduced, then fixed (spec-pyforge-atlas ATLAS-CAP-13, ATLAS-CAP-55, ATLAS-CAP-65, ATLAS-CAP-66, ATLAS-CAP-73)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The review of 2026-11-24 at main `7da08791f3` left six atlas defects below high severity as one open row, `DW-atlas-review-2026-11-24-1`: one confirmed by the session lead, five reviewer-reported and not re-traced.
**HARD boundaries:**
- Every defect is reproduced by a failing test before it is fixed; one the tree does not show is closed as not a defect, with the test that shows it kept.
- No flag: each fix restores behaviour a shipped capability already states.
- No dataset, catalog entry, pipeline or dependency is added (`tomllib` is the standard library's), and no exit code outside the frozen domain.
- The other manifest readers (`pixi.toml`, requirements, pip and conda lists, the SBOM passthroughs) and the registries other than LuaRocks are untouched.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route.

## Requirements

- ATLAS-CAP-13: any manifest becomes one comparable inventory, behind one exit code
- ATLAS-CAP-55: operator surface
- ATLAS-CAP-65: VCS and registry fetches cover the full universe, credentialed on opt-in
- ATLAS-CAP-66: the Basilisk population runs
- ATLAS-CAP-73: the public contract is written beside the Spec and held to the code

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-13, ATLAS-CAP-55, ATLAS-CAP-65, ATLAS-CAP-66, ATLAS-CAP-73 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 52` (ledger key `epic-52`: done).
