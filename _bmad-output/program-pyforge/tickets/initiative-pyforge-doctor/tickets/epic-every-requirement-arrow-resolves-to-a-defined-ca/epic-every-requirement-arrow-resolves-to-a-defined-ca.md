---
type: epic
title: "Every requirement arrow resolves to a defined capability (spec-pyforge-doctor CAP-92, CAP-93; FR-14..FR-16)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-92, DOCTOR-CAP-93]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every requirement arrow resolves to a defined capability (spec-pyforge-doctor DOCTOR-CAP-92, DOCTOR-CAP-93; FR-14..FR-16)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it"). The 2026-09-16/17 folds wrote the PRDs' `FR-n ← CAP-m` arrows by counting, and `fr-without-cap` (Story 25.2) could not tell: it checked that a cited number existed somewhere in an open Spec. Story 50.1 makes the rule the Guild amended on 2026-10-26 (`spec-one-chain-per-station` CHNSTN-CAP-5; CHAIN-STANDARD § 12) enforced: every requirement definition is read (dotted and lettered ids included), every cite resolves against a capability definition line in the named Spec, a non-CAP arrow, an unhyphenated or duplicate id and a counted run are FAIL on new findings only, and the baseline only shrinks. It also closes doctor's own rows: FR-14 cites DOCTOR-CAP-9, FR-15 cites the new DOCTOR-CAP-93 (no capability carried it), FR-16 gets the PRD heading it never had, and the Spec's 88 cut or placeholder bullets are restored. The anchor story of the one-PR effort. A feature under DOCTOR-CAP-92, `flag-exempt: detector-or-gate`.
**HARD boundaries:**
- Every check stays on `Source.FR_WITHOUT_CAP`; findings fail only when new against `docs/governance/fr-baseline.json`; the advisory score never changes the exit code.
- A bare `CAP-m` resolves against the station Spec only; `spec-<x> CAP-m` against the named Spec only; mentions never resolve.
- `scripts/fr_baseline.py --prune` only removes; no detector edits a PRD.
- `doctor check` stays inside its five-second CPU budget.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it").

## Requirements

- DOCTOR-CAP-92: every requirement arrow resolves to a defined capability, and a counted run is named
- DOCTOR-CAP-93: Doctor holds the verdict for every conformance detector

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-92, DOCTOR-CAP-93 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 50` (ledger key `epic-50`: done).
