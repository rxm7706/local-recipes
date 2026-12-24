---
type: epic
title: "Doctor runs the specification linter from its own package (DOCTOR-CAP-114)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-114, DOCTOR-REQ-43]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Doctor runs the specification linter from its own package (DOCTOR-CAP-114)

## Description

Minted 2026-12-22 from the station Dream's entry of that date, "Doctor carries the specification linter, because BMAD v7.3.0 ships none". BMAD v7.3.0 ships no `spec_lint.py` and its setup deletes the installed copy. This epic moves the v7.2.1 linter into Doctor's package, so the `spec-lint` gate keeps judging after the upgrade.

## Outcome

The `spec-lint` gate measures every initiative on a tree that holds no linter under `_bmad/`.

## Requirements

- DOCTOR-CAP-114: Doctor shall run the specification linter from its own package.
- DOCTOR-REQ-43 (FR-43): Doctor's spec-lint source shall read its linter from Doctor's package, never from the BMAD install. ← DOCTOR-CAP-114

## Done when

- Story 87.1 is done and DOCTOR-CAP-114 holds.

## Boundaries

- Non-goal: a change to the linter's rules or to which files it reads.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-22
