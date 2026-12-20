---
type: epic
title: "The documentation refresh's deferred rows close (spec-pyforge-doctor CAP-84, CAP-2, CAP-3)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-2, DOCTOR-CAP-3, DOCTOR-CAP-84]
sources: []
companions: []
after: []
status: done
risk: low
---

# The documentation refresh's deferred rows close (spec-pyforge-doctor DOCTOR-CAP-84, DOCTOR-CAP-2, DOCTOR-CAP-3)

## Description

Minted 2026-11-18 from the station Dream's entry of the same date on the operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW.. AND NOT LEAVE ANYTHING FOR LATER", "JUST USE ctranslate2 and remove the other one", "we should continue to support manticore and antigravity", "we still want to do everything in this session as one PR". Epic 59 opened seven deferred-work rows; this epic closes doctor's own and the documentation ones, and steward Epic 126 and mason Epic 40 close the rest.
**HARD boundaries:**
- Every fix lands on branch `docs-full-refresh-2026-11-17`, the one PR (#2373); no row is left open for a later change unless the operator alone can close it.
- A compiled skill is updated by its own tool, a `SPEC.md` by its memlog and re-derive, a generated page by its generator.
- No assertion that holds on Linux is weakened.

## Outcome

Minted 2026-11-18 from the station Dream's entry of the same date on the operator ruling of 2026-11-18: "THIS MACHINE WILL BE A FIRST CLASS DEVELOPMENT HOST -- JUST FIX ALL THE DEFERRED ROW ITEMS NOW..

## Requirements

- DOCTOR-CAP-2: An operator can run `doctor monitor --fleet --watch <axis>[,<axis>...]` for one normalized, source-tagged fleet-pulse view
- DOCTOR-CAP-3: An operator triaging a target can run `doctor diagnose --target <target> --prescribe` for a partitioned, ranked prescription
- DOCTOR-CAP-84: documentation currency: every mapped page is generated, authored-and-verified, or a pointer, and the change that invalidates a page reds the PR that made it

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-2, DOCTOR-CAP-3, DOCTOR-CAP-84 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 60` (ledger key `epic-60`: done).
