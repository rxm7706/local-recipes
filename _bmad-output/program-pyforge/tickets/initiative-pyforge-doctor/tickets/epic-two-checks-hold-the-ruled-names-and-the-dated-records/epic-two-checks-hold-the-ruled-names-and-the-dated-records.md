---
type: epic
title: "Two checks hold the ruled names and the dated records (DOCTOR-CAP-117, DOCTOR-CAP-118)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-117, DOCTOR-CAP-118]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
status: done
risk: medium
refined: true
surface: ["scripts/canonical_names_check.py", "scripts/record_loss_check.py", "tests/scripts/test_canonical_names_check.py", "tests/scripts/test_record_loss_check.py", "scripts/spec_surface_allowlist.txt"]
---

# Two checks hold the ruled names and the dated records (DOCTOR-CAP-117, DOCTOR-CAP-118)

## Description

Minted 2026-12-26 from the station Dream's entry of that date, "A rename is held by a check, and a dated record keeps its words". The estate's names were ruled that day and a rename followed. This epic holds the rename and the records with two repository checks.

## Outcome

A change that brings back a ruled-out name, or takes a dated record out of the tree, is named before it merges.

## Requirements

- DOCTOR-CAP-117: Doctor shall name, by file and line, each ruled-out name in a living file, or say that it cannot judge.
- DOCTOR-CAP-118: Doctor shall name each dated record that a change deletes, empties, replaces, moves or cuts, or say that it cannot judge.

## Done when

- Story 91.1 is done, and DOCTOR-CAP-117 and DOCTOR-CAP-118 hold.

## Boundaries

- Non-goal: making `record-loss-check` strict in the merge bar; that is a separate ruling.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-26
