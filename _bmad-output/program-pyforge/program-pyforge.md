---
type: program
title: "PyForge: eight stations build, check, publish and remember the conda-forge factory"
sources: [docs/dreams/README.md]
companions: [_bmad-output/PROJECTS.md, docs/governance/bmad-v7-conversion-judgments.toml]
after: []
status: in-progress
risk: medium
---

# PyForge

## Description

The PyForge control plane in `rxm7706/local-recipes`: the eight `pyforge-<station>` packages, each planned as one
initiative of this program, and a ninth initiative, `initiative-pyforge-guild`, for the governance every station
shares. Each station initiative was converted from its v6 planning folder under `_bmad-output/projects/` by
`scripts/bmad_v7_convert.py` (steward Story 164.3); the guild initiative is written by hand here and filled by
steward Story 164.10.

## Outcome

Every Story of every station is one ticket in one tree that BMAD v7's `tickets.py` reads, so the factory plans,
builds and reports on v7.

## Capabilities

| ID | Capability / Workstream | Owning Children | OKRs Moved |
| --- | --- | --- | --- |
| INIT-01 | atlas: the conda-forge data factory | initiative-pyforge-atlas | |
| INIT-02 | doctor: pre-flight and fleet-watch diagnostics | initiative-pyforge-doctor | |
| INIT-03 | herald: derived docs, decks and the docs site | initiative-pyforge-herald | |
| INIT-04 | marshal: the deterministic BMAD loop and dispatch | initiative-pyforge-marshal | |
| INIT-05 | mason: recipe builds, shipping and submission | initiative-pyforge-mason | |
| INIT-06 | scribe: team memory, capture and recall | initiative-pyforge-scribe | |
| INIT-07 | steward: the provisioner, the platform host and the estate | initiative-pyforge-steward | |
| INIT-08 | warden: dependency hygiene and the vulnerability gate | initiative-pyforge-warden | |
| INIT-09 | guild: the governance every station shares | initiative-pyforge-guild | |

## Done when

- `python _bmad/method/scripts/tickets.py status _bmad-output/program-pyforge` exits 0 with no problem.

## References

- dream — docs/dreams/README.md
- judgments — docs/governance/bmad-v7-conversion-judgments.toml

## Notes

- Written by hand (steward Story 164.3, spec-pyforge-steward CAP-194); the station initiatives under `tickets/` are the conversion script's output.
