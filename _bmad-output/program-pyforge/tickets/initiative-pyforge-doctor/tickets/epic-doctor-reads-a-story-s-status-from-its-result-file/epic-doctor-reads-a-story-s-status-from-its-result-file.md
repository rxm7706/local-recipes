---
type: epic
title: "Doctor reads a Story's status from its result file (DOCTOR-CAP-115)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-115, DOCTOR-REQ-44]
sources: [docs/dreams/pyforge-doctor.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Doctor reads a Story's status from its result file (DOCTOR-CAP-115)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "A Story whose status sits in a result file is a Story the ledger checks cannot see". BMAD v7.3.0's build writes a result file where earlier builds wrote a plan. Doctor's reader of plan statuses in git history matches plan files only, so `ledger-regression`, a gate in CI, and marshal's durability check return nothing for a Story that has only a result file, `ledger-direction` warns that such a Story is done but not merged (Story 88.1's review), and the specification linter reads a status from a plan only.

## Outcome

Every Doctor check that reads a Story's status reads it from a result file as from a plan, and a test holds the result-only Stories of the live tree as seen.

## Requirements

- DOCTOR-CAP-115: Doctor shall read a Story's status from its result file wherever it reads one from a plan.
- DOCTOR-REQ-44 (FR-44): Doctor's ledger sources shall read a Story's status at a revision from its result file as from its plan. ← DOCTOR-CAP-115

## Done when

- Stories 88.1 and 88.2 are done.
- The reader of plan statuses at a revision returns each result-only Story of the live tree; the test that says so fails on the reader as it stood.
- `spec-lint` exits 0 on the live tree and skips a done result-only Story.

## Boundaries

- The linter's copy is not edited: its digest test holds it byte for byte (DOCTOR-CAP-114).
- The checks that read the joined ticket tree already see a result file and are not changed.
- A ticket with both a plan and a result file stays an error of the ticket tree, as it is today.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
- dream — docs/dreams/pyforge-doctor.md, the entry of 2026-12-24, "A Story whose status sits in a result file is a Story the ledger checks cannot see"
