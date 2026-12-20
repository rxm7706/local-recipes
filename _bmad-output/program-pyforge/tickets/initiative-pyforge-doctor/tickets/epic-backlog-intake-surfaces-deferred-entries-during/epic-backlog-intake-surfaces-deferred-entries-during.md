---
type: epic
title: "Backlog-intake surfaces deferred entries during story drafting"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-10]
sources: []
companions: []
after: []
status: done
risk: low
---

# Backlog-intake surfaces deferred entries during story drafting

## Description

**Spec binding.** Decomposes `spec-backlog-intake-check` (this station's `specs/` dir; split
2026-08-21 from `spec-deferred-work-resolution-sweep`'s former DOCTOR-CAP-33, owner-dream
`docs/dreams/deferred-work-resolution-sweep.md`). Trigger mechanism resolved in that Spec's
Assumptions (not left as an Open Question): a `pyforge.doctor.sources` detector / `doctor` CLI
verb, invoked manually by a drafting session — matching every other Doctor capability's shape,
not a hook into `bmad-create-story` (retired in 6.11)/`bmad-create-epics-and-stories`'s own prompt instructions.

## Outcome

Spec binding.

## Requirements

- DOCTOR-CAP-10: WHEN a story or spec is drafted for an epic, Doctor shall surface tracked deferred-work entries that name that epic as candidate acceptance criteria.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
