---
type: epic
title: "`AGENTS.md` names the result file, and says `marshal factory loop` is parked (SCRIBE-REQ-29)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-REQ-29, SCRIBE-CAP-27]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
status: done
risk: low
refined: true
---

# `AGENTS.md` names the result file, and says `marshal factory loop` is parked (SCRIBE-REQ-29)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "`AGENTS.md` names a Story's result file, and says `loop` is parked". `AGENTS.md` says a Story's plan holds its only status and offers `marshal factory dispatch` or `loop`. Since BMAD v7.3.0 a build's status sits in a result file, and `loop` refuses while the loop homes are parked. The operator ruled on 2026-12-24: "Reword both (Recommended)".

## Outcome

Every harness reads, in the one file that carries the contract, where a Story's status is and that `loop` is parked.

## Requirements

- SCRIBE-REQ-29 (FR-62): `AGENTS.md` shall name a Story's result file beside its plan as the holder of its status, and name `marshal factory loop` as parked ← SCRIBE-CAP-27
- SCRIBE-CAP-27: `AGENTS.md` shall be the only place the estate's cross-tool contract is written, each harness loading it natively or through a one-line pointer.

## Done when

- Story 49.1 is done.
- `AGENTS.md` item 2 names the result file beside the plan, and item 3 says `loop` is parked.
- `test_instruction_surface_parity.py` passes and `governance-currency` exits 0.

## Boundaries

- Marshal's seed template for the same section is marshal Story 142.3's.
- The `bmad:context` block of `AGENTS.md` is not edited by hand; `bmad-project-context` refreshes it.
- No rule of the file other than the two lines changes, but behavioural guidelines 6 and 7: item 2 points at them, and the operator
  ruled on 2026-12-24 to reword them too ("Reword it too (Recommended)", the steward Dream's entry "The operator rules on what the
  reviews and the closure checks found").

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
- dream — docs/dreams/pyforge-scribe.md, the entry of 2026-12-24, "`AGENTS.md` names a Story's result file, and says `loop` is parked"

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
