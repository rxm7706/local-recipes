---
type: epic
title: "The orphan check treats oracle-map and contract as conventional folders (DOCTOR-CAP-42)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-42]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: low
refined: true
surface: ["src/shared/packages/pyforge-doctor/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/**", "_bmad-output/projects/pyforge-doctor/implementation-artifacts/**", ".gitignore", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json"]
updated: 2026-12-31
---

# The orphan check treats oracle-map and contract as conventional folders (DOCTOR-CAP-42)

## Description

Minted 2026-12-31 from the steward Dream's Wave 4 step 1. Doctor's orphan check treats `oracle-map/` and `contract/` as ordinary folders. On steward the search times out and judges nothing.

## Outcome

The orphan check finishes on steward and treats `oracle-map/` and `contract/` as conventional folders.

## Requirements

- **REQ-01 — folders:** The orphan check shall treat `oracle-map` and `contract` as conventional directories.
- **REQ-02 — finish:** WHEN the orphan check runs on steward, it shall finish inside its 30 second search limit.
- **REQ-03 — judge:** WHEN the orphan check finishes, it shall judge the files it walked.

## Done when

- `oracle-map/` and `contract/` are conventional folders of the orphan check.
- Steward's orphan search finishes and judges the tree.

## Boundaries

- Non-goal: Changing which files the orphan check otherwise calls conventional.
- Non-goal: The spec-surface stamp, which doctor Story 94.1 carries.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-42
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-42

## Notes

- Decision: 2026-12-31 — minted for Wave 4 step 1c. Epic 9 is done. A new epic holds this fix so the planning PR does not reopen a done epic.

