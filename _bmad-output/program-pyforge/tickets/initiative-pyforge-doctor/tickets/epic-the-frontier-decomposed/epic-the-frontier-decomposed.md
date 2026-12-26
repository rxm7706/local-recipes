---
type: epic
title: "The frontier, decomposed (v1.x — added 2026-08-02)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-10, DOCTOR-REQ-11, DOCTOR-REQ-12, DOCTOR-REQ-13, DOCTOR-CAP-5, DOCTOR-CAP-6, DOCTOR-CAP-7, DOCTOR-CAP-8]
sources: []
companions: []
after: []
status: done
risk: low
---

# The frontier, decomposed (v1.x — added 2026-08-02)

## Description

Four extensions to the walking skeleton, each a pure synthesis/wiring layer over Epics 1-3's already-shipped output — zero new gather paths, zero new scanning instruments. Sequenced strictly after Epics 1-3 ship; this is the one epic in this project that genuinely requires its predecessors to function, not just to be more valuable.

## Outcome

Four extensions to the walking skeleton, each a pure synthesis/wiring layer over Epics 1-3's already-shipped output — zero new gather paths, zero new scanning instruments.

## Requirements

- DOCTOR-REQ-10 (FR-10): Health scoring ← DOCTOR-CAP-5
- DOCTOR-REQ-11 (FR-11): Persistent fleet-health surface ← DOCTOR-CAP-6
- DOCTOR-REQ-12 (FR-12): Adoption-tracking watch axis ← DOCTOR-CAP-7
- DOCTOR-REQ-13 (FR-13): Safe upgrade-path recommendation ← DOCTOR-CAP-8
- DOCTOR-CAP-5: Doctor shall show a composite health grade from A to F for each dependency, aggregated from its already-gathered findings, with no new scanning engine.
- DOCTOR-CAP-6: Doctor shall show the fleet's health as a tracked, at-a-glance surface, not a point-in-time `monitor --fleet` snapshot.
- DOCTOR-CAP-7: WHEN an operator adds `adoption` to `monitor --fleet`'s `--watch` set, Doctor shall return conda_forge_atlas's adoption-stage and version-downloads signals in the standard finding shape.
- DOCTOR-CAP-8: Doctor shall name a specific next-safe-version target in a prescription from `diagnose --prescribe`.

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-10, DOCTOR-REQ-11, DOCTOR-REQ-12, DOCTOR-REQ-13 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
