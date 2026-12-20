---
type: epic
title: "The cutover's detectors read the real ledger and the writer lock, and a source that measured nothing is never a pass (spec-pyforge-doctor CAP-93, CAP-94, CAP-95, CAP-100)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-93, DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-100, DOCTOR-REQ-25, DOCTOR-REQ-26, DOCTOR-REQ-27, DOCTOR-REQ-32]
sources: []
companions: []
after: []
status: done
risk: low
---

# The cutover's detectors read the real ledger and the writer lock, and a source that measured nothing is never a pass (spec-pyforge-doctor DOCTOR-CAP-93, DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-100)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the three 2026-11-10 entries; 'Accept all, run mint'). At main `82a2b18828` `frozen-path-changed` read a manifest that never existed and answered OK, `capability-ledger` matched rows by id alone with no expiry clock, the aggregate read a source that measured nothing as `pass` (27 of the 29 `detectors-ci` Doctor sources exit 0 over an empty tree), and only one session hook guarded a chain write off the writer. Stories 56.1 to 56.5 make the two ledger detectors read the v1 ledger, give the aggregate the word `unmeasured` (a warning the merge bar does not fail on), make each source say when it found no subject, and add the `writer-lock` source, the branch half of the chain-write guard. One of the eight station chains of the single PR from branch `cutover-readiness-2026-11-10`.
**HARD boundaries:**
- No new behaviour beyond the capability text and no new kill switch (ruling of 2026-11-10); every check is `flag-exempt: detector-or-gate`.
- The sources dispatcher keeps `{0, 2, 130}` (AD-2); the aggregate keeps `{0, 1, 2}` (AD-15); no source leaves `detectors-ci` or changes scope.
- A source reads the ledger, the roster and the flag files as data and imports no station (AD-1, AD-11); every git read goes through `cli_bridge.run_git` (AD-5).
- No detector decides when `pyforge.cutover_root` flips: the operator flips it by hand once the Launch slice is proven.
- `SPEC.md` is never hand-edited; no build story appends a `Surface reconcile` line to another Spec's memlog or runs a stamp (Story 58.4 stamps once, last).

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's rulings of 2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the three 2026-11-10 entries; 'Accept all, run mint').

## Requirements

- DOCTOR-CAP-93: Doctor holds the verdict for every conformance detector
- DOCTOR-CAP-94: a change under a rebuilding capability's frozen paths is named
- DOCTOR-CAP-95: every ledger row is true to its capability, its Spec and its expiry
- DOCTOR-CAP-100: a chain write off the writer is named
- CAPBLT-CAP-2: Extract detector.
- CUTOVR-CAP-8: The root-of-record flag is the writer lock.
- DOCTOR-REQ-25 (FR-25): Doctor shall name a change under a rebuilding capability's frozen paths as a finding. ← DOCTOR-CAP-94
- DOCTOR-REQ-26 (FR-26): Doctor shall name a capability-ledger row whose heading, Spec, mode or expiry is untrue as a finding. ← DOCTOR-CAP-95, DOCTOR-CAP-87
- DOCTOR-REQ-27 (FR-27): Doctor shall read a conformance detector that measured nothing as unmeasured, never as pass. ← DOCTOR-CAP-93
- DOCTOR-REQ-32 (FR-32): Doctor shall name, for every harness, a chain write on a checkout that is not the writer. ← DOCTOR-CAP-100

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-93, DOCTOR-CAP-94, DOCTOR-CAP-95, DOCTOR-CAP-100 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 56` (ledger key `epic-56`: done).
