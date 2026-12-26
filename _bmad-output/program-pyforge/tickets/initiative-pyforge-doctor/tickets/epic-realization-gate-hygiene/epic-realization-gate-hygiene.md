---
type: epic
title: "Realization-gate hygiene (fleet readiness 2026-09-09)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-69, DOCTOR-CAP-57, DOCTOR-CAP-71, DOCTOR-CAP-28, DOCTOR-CAP-34, DOCTOR-CAP-19, DOCTOR-CAP-72, DOCTOR-CAP-74, DOCTOR-CAP-76, DOCTOR-CAP-109, DOCTOR-REQ-41]
sources: []
companions: []
after: []
status: done
risk: low
---

# Realization-gate hygiene (fleet readiness 2026-09-09)

## Description

**Spec binding.** The doctor half of the fleet-readiness decision batch
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md`,
operator-approved 2026-09-09 — § 2.3 **C8**, § 2.4 **D1/D2/D3/D5**, and the Class B doctor rows).
Two things bind here that a Class-B status flip cannot: every `board.py` / `chain.py` /
`sibling_dreams.py` change in C8 is **code**, so it lands as a story, never as a Spec edit; and the
two Specs minted this pass from new doctor Dreams (`spec-capability-effect-check`,
`spec-status-body-consistency`) carry the batch's own realization gate into doctor's chain.
Covered Specs: `spec-fleet-hygiene-verification-exemplar-program` (CAP-3's defect class, reached by
a third route), `spec-sibling-dreams-drift` (CAP-1 re-keyed), `spec-pixi-candidate-currency` (CAP-4),
`spec-deferred-work-resolution-sweep` (CAP-9), `spec-capability-effect-check` (CAP-1..3),
`spec-status-body-consistency` (CAP-1..5), plus `spec-pyforge-doctor`'s own `sources/board.py`
registry scope. **HARD boundaries, unchanged:** every finding stays advisory — `warn` at most, never
a second PR verdict (`pyforge.doctor.verdict.exit_code_for` is the sole exit-code owner, pinned by
`tests/meta/test_verdict_sole_ownership.py`); every source is a read-only gather (NFR-1); a new
detector joins `detectors` only after its fixture proves it fails **open** and says so.

## Outcome

Spec binding.

## Requirements

- DOCTOR-CAP-69: Doctor's advisory `pixi_currency.py` check shall warn when a pixi-currency ledger section trails `pixi.toml` by over 30 commits (retired 2026-12-06).
- DOCTOR-CAP-57: Doctor shall judge a Spec decomposed by whether its real `CAP-N` ids trace to actual stories, not by its slug appearing in prose.
- DOCTOR-CAP-71: Doctor shall periodically diff shared Dream titles against the OT mgmt-wf repo and name Dreams whose status, owner or content hash diverge, warn-only.
- DOCTOR-CAP-28: The sweep shall attempt a structural or grep-level check first for mechanically checkable claims and escalate to an agent read only for judgment.
- DOCTOR-CAP-34: Doctor's deferred-work intake shall refuse or flag an entry that cites no resolvable `location:`.
- DOCTOR-CAP-19: Doctor shall show the new source in its report and in `fleet-picture`'s ATTENTION block beside `story-status-check`.
- DOCTOR-CAP-72: Doctor shall report a body that states `N of M` stories or capabilities with N below M under `status: realized`, `shipped` or `done`.
- DOCTOR-CAP-74: Doctor shall report a body under `realized` or `shipped` whose section headings or lead sentences are still forward-looking.
- DOCTOR-CAP-76: Doctor shall add a `report-schema.json` entry and detectors membership, so the finding appears beside `dream-vocab`.
- DOCTOR-CAP-109: WHEN a paragraph under a dated fold heading is verbatim in its archive, Doctor's status-body-consistency source shall skip it (retired 2026-12-26: no archive is kept).
- DOCTOR-REQ-41 (FR-41): Doctor's status-body-consistency source shall skip a paragraph under a dated `(folded from X)` heading that X's archive copy carries verbatim (retired 2026-12-26: no archive is kept). ← DOCTOR-CAP-109

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-69 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
