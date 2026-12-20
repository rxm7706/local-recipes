---
type: epic
title: "The sibling drift check records a human acknowledgement and knows where the sibling went (spec-pyforge-doctor CAP-82)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-82]
sources: []
companions: []
after: []
status: done
risk: low
---

# The sibling drift check records a human acknowledgement and knows where the sibling went (spec-pyforge-doctor DOCTOR-CAP-82)

## Description

Minted 2026-09-19 (evening) from `spec-pyforge-doctor` DOCTOR-CAP-82, seeded the same evening in `docs/dreams/pyforge-doctor.md`'s
Realization log (Dream-append-first). The first live run with an operator token (`DW-OPS-2026-09-19-6`) found six locally
`archived` Dreams diverging from their pre-fold sibling copies — expected fold fallout the check cannot be told about, so
they re-fire forever and would drown a real change — and that the sibling repo has moved (`OT-FT-CDO/…` →
`ot-ai/mgmt-wf-python-modernization`, reachable only through a 301 the code does not know about).
**HARD boundaries:** read-only toward the sibling (never a sync engine, no content copied — only a hash recorded on the
LOCAL Dream); the unreachable / unauthenticated paths stay warn + fail-open; a new epic because Epic 16 (DOCTOR-CAP-71) is `done`.

## Outcome

Minted 2026-09-19 (evening) from `spec-pyforge-doctor` DOCTOR-CAP-82, seeded the same evening in `docs/dreams/pyforge-doctor.md`'s Realization log (Dream-append-first).

## Requirements

- DOCTOR-CAP-82: the sibling drift check honours a per-Dream acknowledgement and follows the sibling's rename

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-82 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
